base = 'https://eldercarematters.com/'
TD = 'border:1px solid #999999;padding:7px;'

def A(name, slug):
    u = base + slug + '/'
    return '<b><a href="' + u + '">' + name + '</a></b><br><span style="font-size:9pt;"><a href="' + u + '">' + u + '</a></span>'

DONE = '<td style="' + TD + 'background:#e6f4ec;color:#006b2b;" width="12%"><b>Done</b></td>'

def row(blog, prob, did):
    return ('<tr><td style="' + TD + '" width="30%">' + blog + '</td><td style="' + TD + '" width="22%">' + prob +
            '</td><td style="' + TD + '" width="36%">' + did + '</td>' + DONE + '</tr>')

def head(color):
    cols = ['Blog', 'Problem', 'What I did', 'Status']
    w = ['30%', '22%', '36%', '12%']
    out = '<tr>'
    for i, c in enumerate(cols):
        out += '<td width="' + w[i] + '" style="background:' + color + ';color:#ffffff;border:1px solid #444444;padding:7px;"><b>' + c + '</b></td>'
    return out + '</tr>'

T = '<table width="100%" style="border-collapse:collapse;width:100%;table-layout:fixed;">'
def H2(t): return '<h2 style="color:#660000;text-decoration:underline;">' + t + '</h2>'
def box(color, bg, big, small):
    return ('<td style="border:2px solid ' + color + ';background:' + bg + ';padding:8px;text-align:center;"><b style="font-size:20px;color:' +
            color + ';">' + big + '</b><br>' + small + '</td>')

h = '<h1 style="color:#660000;text-decoration:underline;">ElderCareMatters Blog Fixes</h1>'
h += '<p style="color:#555555;">Date: 16 Nov 2026. Checked the 10 newest posts, the new Medicare post and one older thin post.</p>'
h += '<table width="100%" style="border-collapse:collapse;width:100%;"><tr>'
h += box('#660000', '#f6e9e9', '13', 'posts checked')
h += box('#008937', '#e6f4ec', '4', 'already fine')
h += box('#b36b00', '#fff3dc', '9', 'posts fixed')
h += box('#1f333d', '#e9edf0', '2', 'thin posts rewritten')
h += box('#008937', '#e6f4ec', '26', 'new images placed')
h += '</tr></table>'

h += H2('1. Content fixes') + T + head('#660000')
h += row(A('Creating a Comfortable and Supportive Home', 'creating-a-comfortable-and-supportive-home-for-older-adults'), 'Only 150 words', 'Rewritten. Now about 1,940 words with all required sections and 8 links')
h += row(A('Guide to Senior Living Options', 'guide-to-senior-living-options-right-fit-loved-one'), 'Only 436 words, no required sections', 'Rewritten. Now about 2,030 words, with table, tour questions, People Also Ask, Conclusion, FAQ')
h += row(A('Memory Care vs. Assisted Living', 'memory-care-vs-assisted-living'), 'No Introduction, People Also Ask, Conclusion or FAQ', 'Added all four (about 620 words). Existing text unchanged')
h += row(A('Assisted Living vs. Home Care', 'assisted-living-vs-home-care'), 'Same four sections missing', 'Added all four (about 640 words). Existing text unchanged')
h += '</table>'

h += H2('2. Image fixes') + T + head('#1f333d')
h += row(A('Medicare Home Health vs Home Care', 'medicare-home-health-vs-home-care') + ' (new)', 'Images looked soft. Banner stretched', 'New sharp photos. Featured image shaped to the banner, 2 body images')
h += row(A('Senior Transportation Options', 'senior-transportation-options'), 'No featured image, no body images', 'Added featured banner and 2 body images')
h += row(A('Medical Alert Systems', 'medical-alert-systems-for-seniors'), 'No body images', 'Added 2 body images')
h += row(A('Who Pays for Respite Care', 'who-pays-for-respite-care'), 'No body images', 'Added 2 body images')
h += row(A('Benefits of Respite Care', 'the-benefits-of-respite-care-for-family-caregivers-2'), 'No body images. Featured image showed a stethoscope and scrubs', 'Replaced the featured image with a non-clinical banner. Added 2 body images')
h += row(A('Adult Day Care vs Nursing Home', 'adult-day-care-vs-nursing-home'), 'No body images', 'Added 2 body images')
h += row(A('Comfortable and Supportive Home', 'creating-a-comfortable-and-supportive-home-for-older-adults'), 'Tiny 141 px featured image, no body images', 'Added sharp featured banner and 2 body images')
h += row(A('Guide to Senior Living Options', 'guide-to-senior-living-options-right-fit-loved-one'), 'Featured image had no description, no body images', 'Added featured banner and 2 body images')
h += row(A('Memory Care vs. Assisted Living', 'memory-care-vs-assisted-living'), 'Images showed wheelchair and scrubs. Descriptions missing', 'Replaced all 3 with homelike non-clinical photos, with descriptions')
h += row(A('Assisted Living vs. Home Care', 'assisted-living-vs-home-care'), 'Images showed wheelchair, scrubs and a blood pressure cuff. One 5 MB image on an outside server', 'Replaced all 3 with non-clinical photos, with descriptions. Nothing hosted outside the site now')
h += '</table>'
h += '<table width="100%" style="border-collapse:collapse;width:100%;"><tr><td style="border:2px solid #008937;background:#e6f4ec;padding:8px;"><b>Image quality.</b> All 26 new images are sharp ChatGPT photos, 1,700 to 2,060 pixels wide, checked for text and clinical items. Every one has a written description. Old versions are backed up.</td></tr></table>'

h += H2('3. Checked and fine')
h += '<table width="100%" style="border-collapse:collapse;width:100%;"><tr><td style="border:2px solid #008937;background:#e6f4ec;padding:8px;">'
h += 'Balancing a Full-Time Job and Caregiving, Adult Day Care 101, How to Choose a Geriatric Care Manager, How Much Does Assisted Living Cost. All have images, enough words and the required sections.</td></tr></table>'

h += H2('4. Needs your decision')
h += '<table width="100%" style="border-collapse:collapse;width:100%;">'
for t in ['<b>Respite benefits address.</b> This post now loads at /the-benefits-of-respite-care-for-family-caregivers-2/ because an older 2025 post holds the original address. Tell me whether to redirect the old one.',
          '<b>Medicare facts.</b> Medicare.gov blocks automated checks. Please spot-check the hours and homebound wording on the Medicare post.',
          '<b>SEO fields.</b> The Medicare post still needs its SEO title and description typed in by hand.']:
    h += '<tr><td style="border:2px solid #b36b00;background:#fff3dc;padding:8px;">' + t + '</td></tr>'
h += '</table>'

open('C:/content-intel/clients/eldercarematters/output/research/ecm-fix/change-log.html', 'w', encoding='utf-8').write(h)
print(len(h), 'chars', h.count('<a href'), 'links')
