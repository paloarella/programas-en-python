import random

class AdvancedChatBot:
    def __init__(self):
        self.running = True
        #crear un diccionario de respuestas
        self.responses = {
            "hola": ["Hola! ¿Cómo estás?", "¡Hola! ¿En qué puedo ayudarte?", "Buenas tardes, ¿qué tal?"],
            "adios": ["Adiós, ¡qué tengas buen día!", "Hasta luego, cuídate", "Nos vemos, !hasta pronto¡"],
            "cómo estás": ["Estoy bien, gracias por preguntar", "¡Genial!, ¿y tú?", "Haciendo lo mejor posible para ayudar!!"],
            "cuál es tu nombre": ["Soy un chatbot simple", "Me llamo bot, ¿y tú?", "No tengo un nombre en específico, soy un asistente virtual"],
            "cuál es tu función": ["Mi función es responder tus preguntas", "Estoy aquí para ayudarte", "Mi trabajo es chatear contigo"]    
        }
        self.default_response = [
            "No estoy seguro de cómo responder a eso",
            "Podrías intentar preguntarme algo más",
            "Lo siento, aún estoy aprendiendo. ¿Podrías preguntar de alguna otra manera?"
        ]
    def start_chat(self):
        print("Chatbot avanzado iniciado. Escribe 'salir' para finalizar.\n")
        while self.running:
            user_message = input("Ingrese el nombre de usuario: ").strip().lower()
            if user_message == 'salir':
                self.running = False 
                print("Chatbot finalizado, hasta luego...")
            else:
                bot_response = self.generate_response(user_message)
                print("Bot:", bot_response)        
    def generate_response(self, user_message):
        #Buscando una respuesta basada en las palabras clave del usuario
        for keyword, response in self.responses.items(): #guardará clave y valor
            if keyword in user_message:
                return random.choice(response)
        #si no encontró una palabra clave, usar una respuesta predeterminada
        return random.choice(self.default_response)
if __name__ == "__main__":
    chatbot = AdvancedChatBot()
    chatbot.start_chat()


