import os

def split_test_file(filename="test_50.txt"):
    if not os.path.exists(filename):
        print(f"[Ошибка] Файл {filename} не найден!")
        return

    # Открываем в кодировке Windows-1251 (ANSI)
    with open(filename, "r", encoding="windows-1251") as f:
        lines = f.readlines()

    blocks = []
    current_block = []
    for line in lines:
        current_block.append(line)
        if line.strip() == "--------------------":
            blocks.append("".join(current_block))
            current_block = []

    if current_block and any(l.strip() for l in current_block):
        blocks.append("".join(current_block) + "\n--------------------\n")

    sizes = [45, 40, 35, 30, 25, 20]
    for size in sizes:
        output_name = f"test_{size}.txt"
        # Записываем строго в ANSI
        with open(output_name, "w", encoding="windows-1251") as f_out:
            f_out.writelines(blocks[:size])
        print(f"[Успех] Создан файл {output_name} ({size} элементов)")

if __name__ == "__main__":
    split_test_file()