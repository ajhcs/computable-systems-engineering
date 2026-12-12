#!/usr/bin/env python3
"""Exercise hosted tools over actual MCP HTTP using public synthetic fixtures."""
import argparse
import asyncio
from hashlib import sha256
import json
from pathlib import Path
from urllib.parse import urlsplit

from mcp import Client

ROOT = Path(__file__).resolve().parents[1]


def require(condition, detail):
    # Release qualification must also enforce checks with python -O.
    if not condition:
        raise RuntimeError(detail)


async def check_guidance(call):
    paths = sorted((ROOT / 'skills').glob('*/SKILL.md'))
    require(len(paths) == 11, f'Expected 11 packaged skills, found {len(paths)}')
    catalog = await call('get_engineering_guidance', {'skill': 'unknown-skill'}, 'error')
    require(sorted(catalog['skills']) == [p.parent.name for p in paths], 'Hosted skill catalog differs')
    digests = {}
    for path in paths:
        relative = path.relative_to(ROOT).as_posix()
        raw = path.read_bytes()
        digest = sha256(raw).hexdigest()
        value = await call('get_engineering_guidance', {'skill': path.parent.name})
        require(value.get('path') == relative, f'Wrong guidance path for {relative}')
        require(value.get('text') == raw.decode('utf-8'), f'Guidance text differs for {relative}')
        require(value.get('sha256') == digest, f'Guidance digest differs for {relative}')
        digests[relative] = digest
    return digests


async def check_prose(call):
    sample = 'Keep the original label.\n'
    digest = sha256(sample.encode()).hexdigest()
    request = {'text': sample, 'kind': 'procedure'}
    budgets = {'sentence_words': 3, 'paragraph_words': 100, 'document_words': 200}
    counts = {'words': 4, 'sentences': 1, 'paragraphs': 1}
    failed = await call('check_engineering_prose', request | budgets, 'fail')
    report = failed['report']
    require(report['counts'] == counts and report['text_sha256'] == digest,
            'Newline-terminated prose was counted or transmitted incorrectly')
    require(report['limits'] == budgets and report['status'] == 'fail' and
            [(f['rule'], f['count'], f['limit']) for f in report['findings']] ==
            [('CSE-PROSE-SENTENCE', 4, 3)], 'Expected a four-word sentence over a three-word limit')
    selected = await call('check_engineering_prose', request | {'sentence_words': 4})
    limits = {'sentence_words': 4, 'paragraph_words': None, 'document_words': None}
    require(selected['report']['limits'] == limits and selected['report']['counts'] == counts,
            'Sentence-only check must preserve the selected budget and counts')
    missing = await call('check_engineering_prose', request, 'error')
    require(missing['error']['code'] == 'invalid_budget', 'Missing limits should produce a budget error')


async def check(url):
    observations = []
    production = urlsplit(url).hostname == 'cse.open-informatics.org'
    def text(name):
        return (ROOT / 'examples' / name).read_text()
    def record(name):
        return json.loads(text(name))
    async with Client(url, read_timeout_seconds=45) as client:
        listing = await client.list_tools()
        advertised = {tool.name for tool in listing.tools}
        require(len(advertised) == len(listing.tools), 'Duplicate tool names')
        for tool in listing.tools:
            readonly = tool.name in ('get_engineering_guidance', 'read_engineering_reference')
            require(tool.annotations.read_only_hint == readonly and
                    not tool.annotations.open_world_hint and not tool.annotations.destructive_hint,
                    f'Unexpected annotations for {tool.name}')
            require(tool.output_schema['type'] == 'object' and 'status' in tool.output_schema['required'],
                    f'Missing structured status for {tool.name}')
        async def call(name, arguments, expected='pass'):
            if production:
                # Leave room for session setup and health checks under 30 requests/minute.
                await asyncio.sleep(2.5)
            reply = await client.call_tool(name, arguments)
            value = reply.structured_content
            require(isinstance(value, dict), f'{name} returned no structured result')
            if value.get('status') != expected:
                error = value.get('error') or value.get('report', {}).get('error', '')
                raise RuntimeError(f"{name} expected {expected}, received {value.get('status')} {error}")
            require(reply.is_error == (expected in ('error', 'incomplete')), f'Wrong error flag for {name}')
            observation = {'tool': name, 'status': expected}
            if 'skill' in arguments:
                observation['skill'] = arguments['skill']
            if name == 'check_engineering_prose' and 'report' in value:
                observation.update({k: value['report'][k] for k in ('limits', 'counts', 'text_sha256')})
            observations.append(observation)
            print('PASS', name, expected, arguments.get('skill', ''), flush=True)
            return value
        guidance = await check_guidance(call)
        await call('read_engineering_reference', {'path': 'docs/queue-analysis.md'})
        await call('read_engineering_reference', {'path': '/etc/passwd'}, 'error')
        await call('check_sysml_model', {'files': {'concept.sysml': text('sysml/concept.sysml')},
                                       'syntax_only': True, 'kind': 'concept'})
        await call('check_sysml_model', {'files': {'../model.sysml': 'package P;'}}, 'error')
        # Keep independently retained exact fixture scope bytes and source bindings.
        concept = {name: text('concept-review/software/' + name)
                   for name in ('concept.sysml', 'scope.json', 'brief.md', 'checks.md')}
        await call('review_system_concept', {'files': concept, 'scope': 'scope.json',
            'scope_sha256': sha256(concept['scope.json'].encode()).hexdigest(),
            'sources': {'BRIEF': 'brief.md', 'CHECKS': 'checks.md'}})
        config = {name: text('configuration-review/' + name)
                  for name in ('current.sysml', 'library.sysml', 'scope.json')}
        await call('review_system_configuration', {'files': config, 'scope': 'scope.json',
            'scope_sha256': sha256(config['scope.json'].encode()).hexdigest()})
        for tool, fixture in [('analyze_engineering_queue', 'queueing/service-pool.json'),
                              ('analyze_system_failures', 'failure-analysis/qualitative.json'),
                              ('check_engineering_calculations', 'calculations/energy-budget.json'),
                              ('check_measure_definition', 'measurement-definitions/request-duration-v1.json'),
                              ('check_finite_model', 'engineering-gallery/water-sampling/finite-scenarios.json')]:
            await call(tool, {'record': record(fixture)})
        await call('analyze_engineering_queue', {'record': record('queueing/service-pool.json'),
                                               'required': ['Missing']}, 'fail')
        await call('check_function_flow', {'record': record('function-flow/order-fulfillment.json')})
        await call('check_function_flow', {'record': {}}, 'unsupported')
        await call('check_engineering_prose', {'text': 'The station records the receipt.',
            'kind': 'description', 'sentence_words': 25, 'paragraph_words': 100, 'document_words': 100})
        await check_prose(call)
        await call('generate_property_tests', {'files': {'ack.sysml': text('sysml/ack.sysml')}})
        context = await call('read_model_context', {'files': {'concept.sysml': text('sysml/concept.sysml')},
                                         'native_name': 'ToolLibraryConcept::AllocateTool'}, 'unknown')
        require(context['report']['retrieval_status'] == 'pass', 'Native context retrieval failed')
        await call('render_function_tree', {'files': {'station.sysml': text('engineering-gallery/water-sampling/station.sysml')},
                                           'view': 'FT_STATION'})
        found = await call('search_engineering_components', {'query': 'pump', 'limit': 2})
        component = found['report']['items'][0]['id']
        await call('inspect_engineering_component', {'component_id': component})
        await call('export_engineering_components', {'component_ids': [component],
            'catalog_sha256': found['report']['catalog_sha256'], 'format': 'drawio'})
        await call('export_engineering_components', {'component_ids': [component],
            'catalog_sha256': '0' * 64, 'format': 'svg'}, 'error')
        exercised = {x['tool'] for x in observations}
        require(advertised == exercised, f'Tool coverage differs for {sorted(advertised ^ exercised)}')
    return {'status': 'pass', 'url': url, 'tools_exercised': len(advertised),
            'guidance_sha256': guidance, 'observations': observations,
            'scope': 'Synthetic MCP HTTP integration; not ChatGPT-client, deployment or directory approval.'}


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--url', default='http://127.0.0.1:8080/mcp')
    p.add_argument('--out', type=Path)
    args = p.parse_args()
    result = asyncio.run(check(args.url))
    if args.out:
        args.out.write_text(json.dumps(result, indent=2) + '\n')
    print(json.dumps({k: v for k, v in result.items() if k != 'observations'}))


if __name__ == '__main__':
    main()
