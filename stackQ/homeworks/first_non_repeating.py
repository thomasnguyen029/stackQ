def first_non_repeating_character(s):
    s1=s
    for i in s1:
        for l in s1:
            s1.remove(i)
            if i not in s1:
                return i
            s1.append(i)
