
def test_greaterthan():
    assert (10 > 5)

def test_greaterthanequalto():
    assert (15 >= 10)

def test_lessthan():
    assert (14 < 20)

def test_lessthanequalto():
    assert (11 <= 15)

def test_equalto():
    assert (15==15)

def test_notequalto():
    assert (15!=14)

def test_containsdata():
    s1="Welcome"
    s2="Every one is Welcome to Pytest"
    assert (s1 in s2)

def test_notcontainsdata():
    s1="python"
    s2="Every one is Welcome to Pytest"
    assert (s1 not in s2)

def test_referencevalue():
    s1="python"
    s2="python"
    assert (s1 is s2)

def test_notreferencevalue():
    s1="typescript"
    s2="javascript"
    assert (s1 is not s2)

def test_startswithdata():
    s1="S G"
    s2="S G Software Testing Institute"
    assert (s2.startswith(s1))

def test_endswithdata():
    s1="Institute"
    s2="S G Software Testing Institute"
    assert (s2.endswith(s1))

def test_listlength():
    list=["mango","Apple","Banana","Ornage"]
    assert (len(list)==4)

def test_tuplecount():
    tuple=("mango","Apple","ornage","mango","watermelon")
    assert (tuple.count("mango")==2)

def test_dictionarydata():
    person={
        "firstname":"Santosh",
        "course":"Research",
        "age":22
    }
    assert (person.get("firstname")=="Santosh")

def test_validateuppercase():
    s1="S G TEST"
    assert (s1.isupper()==True)

def test_validatelowercase():
    s1="s g test"
    assert (s1.islower()==True)

def test_validatetitle():
    s1="Python Program Language"
    assert (s1.istitle()==True)

def test_validatenottitle():
    s1="Python program Language"
    assert (s1.istitle()==False)