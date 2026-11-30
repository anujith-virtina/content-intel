import json
D = 'C:/content-intel/clients/eldercarematters/output/images-chatgpt-2026-11-16/'
def f(c): return D + c + '.png'
specs = {
 283714: {"slug": "adult-day-care-vs-nursing-home", "featured": None,
  "body": [{"pexels": f('ADC-1'), "alt": "Older adults and a staff member laugh together while painting watercolours at a bright community centre table", "h2": "The Real Difference Is Who Is Responsible Overnight"},
           {"pexels": f('ADC-2'), "alt": "A group of older adults chat and laugh over lunch at tables in a bright community room", "h2": "Is There an Option Between the Two?"}]},
 283334: {"slug": "creating-a-comfortable-and-supportive-home",
  "featured": {"pexels": f('HOM-F'), "ratio": 2.76, "fy": 0.5, "alt": "A woman in her seventies reads in an armchair beside a lamp in a bright, tidy and comfortable living room"},
  "body": [{"pexels": f('HOM-1'), "alt": "An older man in glasses reads a book in a comfortable armchair with a plaid throw and a warm lamp at home", "h2": "How Can You Support Comfort and Dignity at Home?"},
           {"pexels": f('HOM-2'), "alt": "An adult son plugs a night light into a hallway wall socket while his smiling mother watches in the evening", "h2": "What Should You Change About Stairs and Lighting?"}]},
 280620: {"slug": "guide-to-senior-living-options",
  "featured": {"pexels": f('SNR-F'), "ratio": 2.76, "fy": 0.0, "alt": "Two older friends laugh together on a sofa in a bright, welcoming senior living community lounge"},
  "body": [{"pexels": f('SNR-2'), "alt": "Older adults chat and eat together at small tables in a bright, restaurant-style community dining room", "h2": "How Do You Choose the Right Senior Living Option?"},
           {"pexels": f('SNR-1'), "alt": "A daughter and her father look around an apartment living room while a staff member gestures during a tour", "h2": "What Should You Ask on a Senior Living Tour?"}]},
 283778: {"slug": "memory-care-vs-assisted-living",
  "featured": {"pexels": f('MCR-F'), "ratio": 2.76, "fy": 0.0, "alt": "An older woman and her adult daughter smile as they look through a photo album on a sofa in a homelike lounge"},
  "body": [{"pexels": f('MCR-1'), "alt": "A woman and an older man share cups of coffee and a relaxed conversation on a sofa in a bright common room", "h2": None},
           {"pexels": f('MCR-2'), "alt": "An older woman and a staff member in a cardigan laugh while folding fresh towels at a table in a sunlit room", "h2": None}]},
 283835: {"slug": "assisted-living-vs-home-care",
  "featured": {"pexels": f('AHC-F'), "ratio": 2.76, "fy": 0.0, "alt": "An older man in an armchair and his adult daughter look at a tablet together at home, thoughtful and calm"},
  "body": [{"pexels": f('AHC-1'), "alt": "A home care aide in a burgundy jumper hands a cup of coffee to an older man at his sunlit kitchen table", "h2": None},
           {"pexels": f('AHC-2'), "alt": "A daughter and her father talk at a dining table with a closed leather folder and a blank notepad between them", "h2": None}]},
}
out = 'C:/content-intel/clients/eldercarematters/output/research/'
for pid, sp in specs.items():
    alts = ([sp['featured']['alt']] if sp['featured'] else []) + [b['alt'] for b in sp['body']]
    for a in alts: assert 80 <= len(a) <= 150, (pid, len(a), a)
    json.dump(sp, open(out + 'ecm_images_%d.json' % pid, 'w', encoding='utf-8'), indent=1)
    print(pid, 'spec ok')
