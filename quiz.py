def get_questions():
    """
    Define a lista de perguntas sobre capitais do mundo
    Returns:
        list: Lista de dicionários com as perguntas
    """
    questions = [
        {
            "question": "Qual é a capital da França?",
            "options": ["Londres", "Madrid", "Paris", "Roma"],
            "correct": 2
        },
        {
            "question": "Qual é a capital do Japão?",
            "options": ["Tóquio", "Pequim", "Seul", "Bangkok"],
            "correct": 0
        },
        {
            "question": "Qual é a capital da Austrália?",
            "options": ["Sydney", "Melbourne", "Perth", "Camberra"],
            "correct": 3
        },
        {
            "question": "Qual é a capital do Canadá?",
            "options": ["Toronto", "Vancouver", "Ottawa", "Montreal"],
            "correct": 2
        },
        {
            "question": "Qual é a capital da Argentina?",
            "options": ["Santiago", "Buenos Aires", "Lima", "Montevidéu"],
            "correct": 1
        }
    ]
    return questions

def ask_question(question):
    """
    Exibe uma pergunta e coleta a resposta do usuário
    Args:
        question (dict): Dicionário contendo a pergunta e opções
    Returns:
        int: Índice da resposta escolhida pelo usuário
    """
    while True:
        print(f"\n{question['question']}")
        for idx, option in enumerate(question['options']):
            print(f"  {idx}: {option}")
        
        answer = input("Sua resposta (número da opção): ").strip()
        
        if not answer.isdigit():
            print("Erro: Por favor digite um número.")
            continue
            
        choice = int(answer)
        if choice < 0 or choice >= len(question['options']):
            print("Erro: Opção inválida.")
            continue
            
        return choice

def check_answer(user_answer, question):
    """
    Verifica se a resposta está correta
    Args:
        user_answer (int): Resposta do usuário
        question (dict): Pergunta com a resposta correta
    Returns:
        bool: True se correto, False se incorreto
    """
    return user_answer == question['correct']

def show_results(questions):
    """
    Mostra o resumo final do quiz
    Args:
        questions (list): Lista de perguntas com as respostas do usuário
    """
    print("\nResumo do Quiz:")
    print("-" * 40)
    
    score = sum(1 for q in questions if q['is_correct'])
    
    for i, q in enumerate(questions, 1):
        print(f"\nPergunta {i}: {q['question']}")
        print(f"Sua resposta: {q['options'][q['user_answer']]}")
        print(f"Resposta correta: {q['options'][q['correct']]}")
        print(f"Status: {'✓ Correto' if q['is_correct'] else '✗ Incorreto'}")
    
    print("\n" + "-" * 40)
    print(f"Pontuação final: {score}/{len(questions)}")

def main():
    """
    Função principal que executa o quiz
    """
    questions = get_questions()
    total_questions = len(questions)

    print("Bem-vindo ao Quiz de Capitais do Mundo!")
    print(f"Total de perguntas: {total_questions}")

    for i, question in enumerate(questions, 1):
        print(f"\nPergunta {i} de {total_questions}")
        user_answer = ask_question(question)
        is_correct = check_answer(user_answer, question)
        
        question['user_answer'] = user_answer
        question['is_correct'] = is_correct

        if is_correct:
            print("Correto!")
        else:
            print(f"Incorreto. A resposta correta era: {question['options'][question['correct']]}")
        
        input("\nPressione Enter para continuar...")

    show_results(questions)

if __name__ == "__main__":
    main()
