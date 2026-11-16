s_emprty_lines = 0
s_words = 0 
with open('student.txt', 'w', encoding='utf-8') as file:
    file.write("Айдана,85\nЕржан,45\n\n,Мадина,94\nАрман,72\nДинара,50\n")
with open('student.txt', 'r', encoding='utf-8') as file:
    for line in file:
        clean_line = line.strip()
        if not clean_line:
            continue
        s_emprty_lines += 1
        words = clean_line.split()
        s_words += len(words)
print("Бос строкалар:", s_emprty_lines)
print("Общий создер:", s_words)


