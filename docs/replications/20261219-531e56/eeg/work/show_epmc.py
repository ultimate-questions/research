import json, sys, textwrap
for fn in sys.argv[1:]:
    d = json.load(open(fn))
    rs = d.get('resultList', {}).get('result', [])
    print('=====', fn, 'hitCount', d.get('hitCount'))
    for r in rs:
        print('id', r.get('id'), 'src', r.get('source'), 'pmid', r.get('pmid'), 'pmcid', r.get('pmcid'), 'doi', r.get('doi'))
        print('title:', r.get('title'))
        print('authors:', r.get('authorString'))
        ji = r.get('journalInfo', {})
        print('journal:', ji.get('journal', {}).get('title'), ji.get('volume'), ji.get('issue'), r.get('pageInfo'), r.get('pubYear'))
        print('isOpenAccess', r.get('isOpenAccess'), 'inEPMC', r.get('inEPMC'), 'inPMC', r.get('inPMC'), 'hasPDF', r.get('hasPDF'), 'hasSuppl', r.get('hasSuppl'), 'license', r.get('license'), 'authMan', r.get('authMan'), 'epmcAuthMan', r.get('epmcAuthMan'), 'nihAuthMan', r.get('nihAuthMan'), 'embargo', r.get('embargoDate'))
        print('citedBy', r.get('citedByCount'), 'pubTypes', r.get('pubTypeList'))
        for u in r.get('fullTextUrlList', {}).get('fullTextUrl', []):
            print('  url:', u.get('availability'), u.get('documentStyle'), u.get('site'), u.get('url'))
        cc = r.get('commentCorrectionList', {}).get('commentCorrection', [])
        for c in cc:
            print('  cc:', c.get('type'), c.get('id'), c.get('source'), c.get('reference'))
        ab = r.get('abstractText')
        print('ABSTRACT:', ab if ab else None)
        print()
