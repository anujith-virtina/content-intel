p='hire-shopify-developers-refresh-2026-11-10.md'
s=open(p,encoding='utf-8').read()
def setans(q,ans):
    global s
    i=s.index('**'+q+'**')
    end=s.index('\n\n**',i) if '\n\n**' in s[i:] else s.index('[AUTHOR BIO',i)
    # answer region may extend over split paragraphs; find next question or bio
    nxt=[x for x in (s.find('\n\n**',i+5), s.find('[AUTHOR BIO',i)) if x!=-1]
    end=min(nxt)
    s=s[:i]+'**'+q+'**\n'+ans+s[end:]
setans('How much does it cost to hire a Shopify developer?',"Price depends on scope, not one standard rate, and catalog size, theme work, integrations and support all change the quote. Virtina bills Shopify work as a fixed price with a time estimate, with a dedicated developer, or by time spent. Ask for a written scope before you compare numbers.")
setans('Should I choose a fixed price or hourly billing?',"Choose a fixed price when the scope is clear, such as a theme build or a migration. Choose hourly billing, or a block of hours, for fixes where the scope is unknown. In every case, agree milestones and the definition of extra work in writing.")
open(p,'w',encoding='utf-8').write(s)
