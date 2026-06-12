import re
import nltk
from nltk.tokenize import word_tokenize
from Sastrawi.Stemmer.StemmerFactory import StemmerFactory

try:
    nltk.data.find("tokenizers/punkt")
except LookupError:
    nltk.download("punkt")

KAMUS_NORMALISASI = {
    "kau": "kamu",
    "lu": "kamu",
    "loe": "kamu",
    "lo": "kamu",
    "kmu": "kamu",
    "anda": "kamu",
    "gw": "saya",
    "gua": "saya",
    "gue": "saya",
    "aku": "saya",
    "hi": "hai",
    "hey": "hai",
    "hei": "hai",
    "helo": "hai",
    "hello": "hai",
    "halo": "hai",
    "vel": "velyn",
    "bot": "velyn",
    "aja": "saja",
    "ampe": "sampai",
    "sampe": "sampai",
    "ama": "sama",
    "gak": "tidak",
    "nggak": "tidak",
    "ga": "tidak",
    "ngga": "tidak",
    "engga": "tidak",
    "enggak": "tidak",
    "gada": "tidak ada",
    "udah": "sudah",
    "dah": "sudah",
    "udh": "sudah",
    "gimana": "bagaimana",
    "gmn": "bagaimana",
    "gmana": "bagaimana",
    "gimna": "bagaimana",
    "apaan": "apa",
    "knp": "kenapa",
    "knapa": "kenapa",
    "napa": "kenapa",
    "dmn": "dimana",
    "dmana": "dimana",
    "pengen": "ingin",
    "pgn": "ingin",
    "mo": "mau",
    "mw": "mau",
    "pingin": "ingin",
    "pen": "ingin",
    "pgen": "ingin",
    "gamau": "tidak mau",
    "gmau": "tidak mau",
    "gkmau": "tidak mau",
    "gakmau": "tidak mau",
    "gitu": "begitu",
    "cuman": "hanya",
    "cuma": "hanya",
    "kaya": "seperti",
    "kayak": "seperti",
    "kyak": "seperti",
    "kyk": "seperti",
    "banget": "sangat",
    "bgt": "sangat",
    "bener": "benar",
    "rekomendasiin": "rekomendasikan",
    "saranin": "sarankan",
    "cariin": "carikan",
    "bandingin": "bandingkan",
    "jelasin": "jelaskan",
    "lanjutin": "lanjutkan",
    "kenalin": "kenalkan",
    "perkenalin": "perkenalkan",
    "nyari": "mencari",
    "nanya": "bertanya",
    "nanyain": "menanyakan",
    "nyeritain": "menceritakan",
    "ngerti": "mengerti",
    "thx": "terima kasih",
    "tengkyu": "terima kasih",
    "thanks": "terima kasih",
    "makasi": "terima kasih",
    "makasih": "terima kasih",
    "trimakasih": "terima kasih",
    "yg": "yang",
    "dgn": "dengan",
    "utk": "untuk",
    "buat": "untuk",
    "krn": "karena",
    "tapi": "tetapi",
    "emang": "memang",
    "kalo": "kalau",
    "klo": "kalau",
    "klau": "kalau",
    "ato": "atau",
    "lbih": "lebih",
    "okay": "oke",
    "ok": "oke",
    "okeh": "oke",
    "ya": "iya",
    "met": "selamat",
    "slamat": "selamat",
    "samlekom": "assalamualaikum",
    "pengertian": "definisi",
    "arti": "definisi",
    "tutorial": "panduan",
    "tutor": "panduan",
    "mudeng": "paham",
    "tau": "tahu",
    "males": "malas",
    "mls": "malas",
    "gajadi": "tidak jadi",
    "gajd": "tidak jadi",
    "skip": "lewati",
    "info": "informasi",
    "req": "request",
    "rekomen": "rekomendasi",
    "recom": "rekomendasi",
    "rekomend": "rekomendasi",
    "rekom": "rekomendasi",
    "recommend": "rekomendasi",
    "cocok": "sesuai",
    "pas": "sesuai",
    "preferensi": "pilihan",
    "opsi": "pilihan",
    "option": "pilihan",
    "serah": "terserah",
    "trsrh": "terserah",
    "database": "data",
    "source": "sumber",
    "compare": "bandingkan",
    "usia": "umur",
    "ganti": "ubah",
    "berbeda": "beda",
    "tuh": "itu",
    "ayok": "ayo",
    "yuk": "ayo",
    "ayuk": "ayo",
    "kelar": "selesai",
    "ni": "ini",
    "pakenya": "pakainya",
    "list": "daftar",
    "random": "acak",
}

STOPWORDS = {
    "yang",
    "dan",
    "atau",
    "pada",
    "dengan",
    "karena",
    "sehingga",
    "bahwa",
    "yaitu",
    "yakni",
    "adalah",
    "ialah",
    "merupakan",
    "akan",
    "sedang",
    "telah",
    "velyn",
    "pun",
    "kah",
    "nih",
    "sih",
    "dong",
    "deh",
    "yah",
    "oh",
    "eh",
    "nah",
    "kok",
    "kan",
    "juga",
    "loh",
    "lah",
    "lho",
    "weh",
    "wih",
    "wah",
    "nya",
    "please",
    "pls",
    "plis",
    "ayo",
    "saja",
    "itu",
    "ini",
    "di",
    "ke",
    "sudah",
    "saat",
}


class TextPreprocessor:
    def __init__(self):
        factory = StemmerFactory()
        self.stemmer = factory.create_stemmer()
        self.kamus = KAMUS_NORMALISASI  
        self.stopwords = STOPWORDS 

    def case_folding(self, text):
        if not isinstance(text, str):
            return ""
        
        text = text.lower()
        text = re.sub(r"[^a-zA-Z\s-]", " ", text)
        text = text.replace("-", " ")
        text = re.sub(r"\s+", " ", text)
        text = text.strip()
        
        return text

    def tokenization(self, text):
        tokens = word_tokenize(text)
        hasil = [t for t in tokens if t.isalpha()]
        return hasil

    def normalization(self, tokens):
        hasil = []
        for token in tokens:
            if token in self.kamus:
                hasil.append(self.kamus[token])
            else:
                hasil.append(token)
        return hasil

    def stopwords_removal(self, tokens):
        hasil = [t for t in tokens if t not in self.stopwords]
        return hasil

    def stemming(self, text):
        hasil = self.stemmer.stem(text)
        return hasil

    def text_preprocessing(self, text):
        if not isinstance(text, str):
            return ""

        text = self.case_folding(text)
        tokens = self.tokenization(text)
        tokens = self.normalization(tokens)
        tokens = self.stopwords_removal(tokens)
        text_gabung = " ".join(tokens)
        input_bersih = self.stemming(text_gabung)

        return input_bersih