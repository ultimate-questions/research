# Access log (all requests made with curl through the preconfigured proxy, 2026-12-18, about 23:10 to 23:40 UTC)

| # | URL | Client | Result | Kept as |
|---|---|---|---|---|
| 1 | https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=PMCID:PMC7617195&resultType=core&format=json | plain curl | HTTP 200, 127134 bytes | src/epmc_search_core.json |
| 2 | https://www.ebi.ac.uk/europepmc/webservices/rest/PMC7617195/fullTextXML | plain curl | HTTP 500 on every one of 6 tries (also HTTP 500 for two open-access control records, PMC13428172 and PMC7759773, so the endpoint itself was failing) | work/attempts/epmc_fullTextXML_http500_response.html |
| 3 | https://www.ebi.ac.uk/europepmc/webservices/rest/PMC7617195/supplementaryFiles | plain curl | 17 tries: HTTP 500 or 503 on 14; HTTP 200 on 3 (23:11 to 23:15 UTC) with a 296-byte XML error bean, text: `<errCode>0</errCode><errMsg>Article with id PMC7617195 is not open access one</errMsg>` | error page: work/attempts/epmc_supplementaryFiles_http500_response.html (the 296-byte reply was shown on screen and not re-obtained later) |
| 4 | https://www.ebi.ac.uk/europepmc/webservices/rest/PMC7617195/supplementaryFiles?includeInlineImage=true | plain curl | HTTP 502, then HTTP 500 | not kept |
| 5 | https://www.ebi.ac.uk/europepmc/webservices/rest/MED/39141852/supplementaryFiles | plain curl | HTTP 404 | not kept |
| 6 | https://pmc.ncbi.nlm.nih.gov/api/oai/v1/mh/?verb=GetRecord&identifier=oai:pubmedcentral.nih.gov:7617195&metadataPrefix=pmc | plain curl | HTTP 200, 103985 bytes, JATS XML with full body, tables and references | src/PMC7617195_oai_pmc.xml |
| 7 | same service, metadataPrefix=oai_dc | plain curl | HTTP 200, 5165 bytes (title, creators, abstract) | not kept (content duplicated in #6) |
| 8 | same service, identifier oai:pubmedcentral.nih.gov:7617195.1 (attempt to get PMC version 1) | plain curl | HTTP 400 `badArgument: identifier must match the format` | not kept |
| 9 | same service, identifier oai:pubmedcentral.nih.gov:11869599 (the version-2 instance id) | plain curl | HTTP 404 `idDoesNotExist` | not kept |
| 10 | https://pmc.ncbi.nlm.nih.gov/articles/PMC7617195/ | curl with a browser-style User-Agent string (first request, made before it was known that the site challenges the default client) | HTTP 200, 433906 bytes, article page | DELETED and not used for any content; only its SHA-256 is kept in work/attempts/pmc_article_browserUA.sha256 |
| 11 | https://pmc.ncbi.nlm.nih.gov/articles/PMC7617195/ | plain curl | HTTP 200 but the body is a reCAPTCHA challenge page (21353 bytes): bot check | not kept |
| 12 | https://pmc.ncbi.nlm.nih.gov/articles/PMC7617195/pdf/nihms-2018757.pdf | both clients | reCAPTCHA challenge page instead of a PDF | not kept |
| 13 | https://pmc.ncbi.nlm.nih.gov/articles/instance/11869599/bin/NIHMS2018757-supplement-Supplemental_Appendix.pdf | both clients | reCAPTCHA challenge page instead of a PDF | not kept |
| 14 | https://pmc.ncbi.nlm.nih.gov/articles/PMC7617195/bin/nihms-2018757-f0001.jpg and .../instance/11869599/bin/nihms-2018757-f0001.jpg (Figure 1 image) | plain curl | reCAPTCHA challenge page | not kept |
| 15 | https://europepmc.org/abstract/MED/39141852 ; https://europepmc.org/articles/PMC7617195?pdf=render ; https://europepmc.org/backend/ptpmcrender.fcgi?accid=PMC7617195&blobtype=pdf | plain curl | HTTP 403, "Just a moment..." challenge page: bot check | not kept |
| 16 | https://europepmc.org/api/fulltextRepo?pprId=PMC7617195&type=FILE&fileName=EMS197475-pdf.pdf | plain curl | HTTP 403, JSON `{"error":"PDF link has expired or is invalid"}` | not kept |
| 17 | https://europepmc.org/ftp/suppl/NON-OA/PMCxxxx195/PMC7617195.zip ; https://europepmc.org/ftp/suppl/OA/PMCxxxx195/PMC7617195.zip ; https://europepmc.org/ftp/suppl/ | plain curl | HTTP 403 challenge page: bot check | not kept |
| 18 | https://ftp.ebi.ac.uk/pub/databases/pmc/suppl/NON-OA/PMCxxxx195/PMC7617195.zip | plain curl | proxy refused the host (not allowed in this session) | - |
| 19 | https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=7617195 ; https://www.ncbi.nlm.nih.gov/pmc/utils/oa/oa.fcgi?id=PMC7617195 | plain curl | proxy refused both hosts | - |
| 20 | https://orbi.uliege.be/handle/2268/323100 (open-access repository link listed in the Europe PMC record) | plain curl | proxy refused the host | - |
| 21 | https://doi.org/10.1056/NEJMoa2400645 | plain curl | HTTP 302 to http://www.nejm.org/doi/10.1056/NEJMoa2400645 ; the publisher host was not reached | - |
| 22 | https://doi.org/api/handles/10.1056/NEJMoa2400645 | plain curl | HTTP 200: URL value http://www.nejm.org/doi/10.1056/NEJMoa2400645 (timestamp 2024-08-14T21:01:04Z) and one administrative value stamped 2025-06-11T22:38:16Z | text recorded here only |
| 23 | https://pubmed.ncbi.nlm.nih.gov/39141852/ and ?format=pubmed | plain curl | HTTP 203 "Checking your browser..." page: bot check | not kept |
| 24 | Europe PMC REST: /MED/39141852/citations, /MED/39141852/references, and 11 /search queries (see src/epmc_*.json) | plain curl | HTTP 200 | src/epmc_*.json |
| 25 | PMC OAI-PMH GetRecord for 19 citing records and 10 cited records | plain curl | 16 + 5 returned full JATS XML; 3 + 5 returned `cannotDisseminateFormat` (see work/fetch_log_secondary.txt and work/fetch_log_cited.txt) | src/secondary/, src/cited/ |

No request was repeated with a different client identity after a bot check was seen, and no network, permission or environment change was requested.
