import json
import pickle
from rekomendasi import Recommender
from chatbot_response import ChatbotResponse
from NLP.intent_handler import PengenalanIntent


class Chatbot:
    def __init__(self, dataset_path, intent_path, template_path, 
                 preprocessor_path, model_path, vectorizer_path):

        # load preprocessor yang udah dilatih buat bersihin text
        file_preprocessor = open(preprocessor_path, "rb")
        self.preprocessor = pickle.load(file_preprocessor)
        file_preprocessor.close()
        
        self.intent_handler = PengenalanIntent(
            intent_path=intent_path,
            model_path=model_path,
            vectorizer_path=vectorizer_path,
            template_path=template_path,
        )
        
        # bikin object recommender buat nyari anime dari dataset
        self.core = Recommender(dataset_path)
        
        # bikin object generator buat format response chatbot
        self.generator = ChatbotResponse(template_path)
        
        # maksimal 5 anime yang ditampilin
        self.max_hasil = 5

    def chat(self, input_user):
        print("Input:", input_user)
        
        input_bersih = self.preprocessor.text_preprocessing(input_user)
        print("Input bersih:", input_bersih)
        
        intent = self.intent_handler.pilih_tag(input_bersih)
        print("Intent:", intent)
        
        # Kondisi khusus #1: Nanyain genre
        if intent == "nanyain_genre":
            penjelasan = self._handle_nanyain_genre(input_bersih)
            return penjelasan
        
        # Kondisi khusus #2: Minta rekomendasi
        if intent == "minta_rekomendasi":
            return self._handle_rekomendasi(input_bersih)
        
        # Selain itu: Langsung ambil response sesuai intent
        return self.intent_handler.ambil_respon(intent)

    def _handle_nanyain_genre(self, input_bersih):
        genre = self.core.ekstrak_genre(input_bersih)
        if len(genre) > 0:
            penjelasan = self.generator.ambil_penjelasan_genre(genre[0])
            if penjelasan:
                return penjelasan
        return self.intent_handler.ambil_respon("nanyain_genre")

    def _handle_rekomendasi(self, input_bersih):
        genre = self.core.ekstrak_genre(input_bersih)
        if len(genre) == 0:
            return self.intent_handler.ambil_respon("minta_rekomendasi")
        df_hasil = self.core.recommender(genre)
        if df_hasil.empty:
            return self.generator.ambil_template_respon("gak_ada_hasil")
        df_top = df_hasil.head(self.max_hasil)
        return self.generator.format_respon_rekomendasi(df_top, genre)