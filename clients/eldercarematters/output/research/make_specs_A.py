import json, re, os
D = 'C:/content-intel/clients/eldercarematters/output/images-chatgpt-2026-11-16/'
def f(c): return D + c + '.png'
specs = {
 284596: {"slug": "medicare-home-health-vs-home-care",
  "featured": {"pexels": f('MED-F'), "ratio": 2.76, "fy": 0.5, "alt": "A smiling older woman and a friendly visiting caregiver chat at a sunny kitchen table at home with a mug and a folder"},
  "body": [{"pexels": f('MED-1'), "alt": "An older man rests his chin on his hand in a floral armchair at home while his daughter sits beside him with tea", "h2": None},
           {"pexels": f('MED-2'), "alt": "An adult daughter writes on a notepad at the kitchen table, a phone beside her, while her mother reads in the background", "h2": None}]},
 283763: {"slug": "senior-transportation-options",
  "featured": {"pexels": f('TRN-F'), "ratio": 2.76, "fy": 0.5, "alt": "A smiling older man rides in the passenger seat while his adult daughter drives, both happy in bright daylight"},
  "body": [{"pexels": f('TRN-1'), "alt": "A volunteer driver holds the car door open for a smiling older woman outside her front door at home", "h2": "Which Senior Transportation Options Fit Which Trips?"},
           {"pexels": f('TRN-2'), "alt": "An older man and a woman in a yellow scarf chat on a bench at a city bus stop as a bus approaches", "h2": "What Happens When a Ride Falls Through?"}]},
 283749: {"slug": "medical-alert-systems-for-seniors", "featured": None,
  "body": [{"pexels": f('ALR-1'), "alt": "An older man in an armchair at home glances at the plain wristband alert device on his wrist", "h2": "Which Type of Medical Alert System Fits Your Parent?"},
           {"pexels": f('ALR-2'), "alt": "An older woman wearing a simple pendant and her adult daughter look at a phone together at a kitchen table", "h2": "What If Your Parent Will Not Wear the Button?"}]},
 283738: {"slug": "who-pays-for-respite-care", "featured": None,
  "body": [{"pexels": f('PAY-1'), "alt": "A couple in their fifties and an older mother review a paper and a laptop together at a dining table", "h2": "Who Is Most Likely to Pay for Your Parent's Respite Care?"},
           {"pexels": f('PAY-2'), "alt": "Two adult siblings and their elderly mother sit at a dining table with a closed folder, talking calmly", "h2": "What If None of These Cover Your Family?"}]},
}
out = 'C:/content-intel/clients/eldercarematters/output/research/'
for pid, sp in specs.items():
    alts = ([sp['featured']['alt']] if sp['featured'] else []) + [b['alt'] for b in sp['body']]
    for a in alts: assert 80 <= len(a) <= 150, (pid, len(a), a)
    json.dump(sp, open(out + 'ecm_images_%d.json' % pid, 'w', encoding='utf-8'), indent=1)
    print(pid, 'spec ok')
