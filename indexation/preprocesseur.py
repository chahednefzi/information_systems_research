import re

STOPWORDS = {
    'the','a','an','and','or','but','in','on','at','to','for','of','with',
    'by','from','is','are','was','were','be','been','being','have','has',
    'had','do','does','did','will','would','could','should','may','might',
    'shall','can','need','dare','ought','used','that','this','these','those',
    'i','you','he','she','it','we','they','me','him','her','us','them',
    'my','your','his','its','our','their','what','which','who','whom',
    'when','where','why','how','all','each','every','both','few','more',
    'most','other','some','such','no','not','only','same','so','than',
    'too','very','just','as','if','then','because','while','about','into',
    'through','during','before','after','above','below','between','out',
    'up','down','over','under','again','here','there','any','also','its',
    # French stopwords
    'le','la','les','un','un','une','des','du','de','et','ou','mais',
    'donc','or','ni','car','ce','cet','cette','ces','mon','ton','son',
    'ma','ta','sa','notre','votre','leur','mes','tes','ses','nos','vos',
    'leurs','je','tu','il','elle','nous','vous','ils','elles','me','te',
    'se','lui','en','y','que','qui','quoi','dont','où','ne','pas','plus',
    'par','sur','avec','dans','pour','entre','vers','chez','sans','sous',
    'contre','avant','après','depuis','pendant','comme','si','au','aux',
    'est','sont','être','avoir','fait','faire','plus','bien','tout','très',
}

def tokenize(text):
    text = text.lower()
    tokens = re.findall(r'\b[a-zA-Zàâäéèêëîïôùûü]{3,}\b', text)
    return tokens

def remove_stopwords(tokens):
    return [t for t in tokens if t not in STOPWORDS and not t.isdigit()]

def preprocess(text):
    tokens = tokenize(text)
    tokens = remove_stopwords(tokens)
    return tokens
