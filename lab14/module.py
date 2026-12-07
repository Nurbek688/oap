print("\n" + "=" * 20 + "Негізгі функция" + "=" * 20)
# scolarship функциясы берілген. Score — студенттің баллы.
def scholarship(score):
# isinstance шарты берілген мәннің сан екенін тексереді
    if not isinstance(score, (int, float)) or isinstance(score, bool):
# raise TyperError шартында мән сан болмаса ошибка шығарады
        raise TypeError("Балл сан болуы керек")
# score шарты баллдың 0-100 аралығында екенін тексереді
    if score < 0 or score > 100:
# raise ValueError шартында балл 100 ден асса немесе 0-ден аз болса, ошибка шығарады
        raise ValueError("Балл 0 мен 100 арасында болуы керек")
# score шартында балл 80 немесе одан жоғары болғанын тексереді
    if score >= 80:
# score шарты орындалса, True қайтарады.
        return True
    else:
# ал керісінше, False қайтарады.
        return False
