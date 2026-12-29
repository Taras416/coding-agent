from soluzione import e_palindromo

def test_1():
    assert e_palindromo('Anna')

def test_2():
    assert e_palindromo('i topi non avevano nipoti')

def test_3():
    assert not e_palindromo('casa')
