#!/bin/bash
cd /c/content-intel/clients/eldercarematters/output/research
export PYTHONIOENCODING=utf-8
python push_ecm_generic.py dementia-diagnosis-first-steps-2026-11-18 1759,1775,13035
python push_ecm_generic.py parent-refuses-to-bathe-2026-11-18 1759,13032,309
python push_ecm_generic.py does-medicare-cover-memory-care-2026-11-18 13035,186,13030
python push_ecm_generic.py parent-cannot-live-alone-signs-2026-11-18 1759,5583,13032
