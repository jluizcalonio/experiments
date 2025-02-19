from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

respostas_chatbot = {
    'oi': 'Olá, como posso ajudá-lo?',
    'como você está?': 'Estou bem, obrigado por perguntar!',
    'adeus': "Até logo! Tenha um ótimo dia!",
}

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/conversa', methods=['POST'])
def conversa():
    mensagem = request.form['mensagem'].lower()
    resposta = respostas_chatbot.get(mensagem, "Desculpe, não entendi. Pode reformular a pergunta?")
    return jsonify(resposta)

if __name__ == "__main__":
    app.run()

