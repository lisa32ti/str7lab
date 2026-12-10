class Node:
    def __init__(self, text, is_question, left=None, right=None):
        self.text = text      
        self.is_question = is_question
        self.left = left         
        self.right = right   


def build_initial_tree():
    # правые ветки «нет»
    fish_node = Node("Рыба", False)
    snake_node = Node("Змея", False)
    breathes_in_water = Node("Оно дышит в воде?", True,
                             left=fish_node, right=snake_node)

    bird_node = Node("Птица", False)
    covered_scales = Node("Оно покрыто чешуей?", True,
                          left=breathes_in_water, right=bird_node)

    dog_node = Node("Собака", False)
    cat_node = Node("Кошка", False)
    barks = Node("Оно лает?", True, left=dog_node, right=cat_node)

    root = Node("Это млекопитающее?", True, left=barks, right=covered_scales)
    return root


def play(node):
    parent = None
    direction = None
    current = node

    while current.is_question:
        answer = ask_yes_no(current.text)
        parent = current
        if answer:               
            direction = 'left'
            current = current.left
        else:                     
            direction = 'right'
            current = current.right

    return current, parent, direction


def ask_yes_no(question):
    while True:
        ans = input(question + " (да/нет): ").strip().lower()
        if ans in ("да", "д", "yes", "y"):
            return True
        if ans in ("нет", "н", "no", "n"):
            return False
        print("Пожалуйста, ответьте «да» или «нет».")


def learn(leaf, parent, direction):
    correct_animal = input("Кого вы загадали? ").strip()

    while True:
        new_q = input(
            f"Какой вопрос позволит отличить «{correct_animal}» "
            f"от «{leaf.text}»? (ответ «да» → «{correct_animal}»): "
        ).strip()
        if new_q:
            break

    new_question = Node(new_q, True)
    new_animal = Node(correct_animal, False)
    new_question.left = new_animal  
    new_question.right = leaf  

    if parent is None:
        return new_question
    if direction == 'left':
        parent.left = new_question
    else:
        parent.right = new_question
    return parent


def run_game():
    root = build_initial_tree()

    print("Загадайте животное, а я попробую угадать.\n")

    while True:
        leaf, parent, direction = play(root)

        answer = ask_yes_no(f"Это {leaf.text}?")

        if answer:
            print("Ура! Я угадал!\n")
        else:
            print("Я не угадал. Давайте я научусь.\n")
            new_root = learn(leaf, parent, direction)
            if new_root is not None:
                root = new_root
            print("Спасибо! Теперь я знаю больше.\n")

        again = input("Сыграем ещё раз? (да/нет): ").strip().lower()
        if again not in ("да", "д", "yes", "y"):
            print("До встречи!")
            break
        print()


if __name__ == "__main__":
    run_game()