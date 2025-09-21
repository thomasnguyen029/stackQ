def is_balanced_parentheses(s):
    a={
        '(':')',
        '[':']',
        '{':'}',
    }
    s.split()
    if len(s)%2!=0:
        return False
    
    mid = len(s) // 2
    list1 = s[:mid]
    list2 = s[mid:]
    list1=list(list1)
    list2=list(list2)
    for i in range(len(list1)):
        if a[list1[i]] != list2[i]:
            return False
    return True