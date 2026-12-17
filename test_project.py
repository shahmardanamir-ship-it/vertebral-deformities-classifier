from project import is_valid_angle, classify, THRESHOLD, get_angle

def test_is_valid_angle():
    assert is_valid_angle(0) == True
    assert is_valid_angle(45) == True
    assert is_valid_angle(180) == True
    assert is_valid_angle(-1) == False
    assert is_valid_angle(200) == False

def test_classify_scoliosis():
    assert classify(9.9, THRESHOLD['SCOLIOSIS']) == 'normal'
    assert classify(10, THRESHOLD['SCOLIOSIS']) == 'mild'
    assert classify(24.9, THRESHOLD['SCOLIOSIS']) == 'mild'
    assert classify(25, THRESHOLD['SCOLIOSIS']) == 'moderate'
    assert classify(39.9, THRESHOLD['SCOLIOSIS']) == 'moderate'
    assert classify(40, THRESHOLD['SCOLIOSIS']) == 'severe'
    assert classify(100, THRESHOLD['SCOLIOSIS']) == 'severe'

def test_classify_kyphosis():
    assert classify(19.9, THRESHOLD['KYPHOSIS']) == 'hypokyphosis'
    assert classify(20, THRESHOLD['KYPHOSIS']) == 'normal'
    assert classify(44.9, THRESHOLD['KYPHOSIS']) == 'normal'
    assert classify(45, THRESHOLD['KYPHOSIS']) == 'hyperkyphosis'
    assert classify(60, THRESHOLD['KYPHOSIS']) == 'hyperkyphosis'

def test_classify_lumbarlordosis():
    assert classify(39.9, THRESHOLD['LUMBARLORDOSIS']) == 'hypolordosis'
    assert classify(40, THRESHOLD['LUMBARLORDOSIS']) == 'normal'
    assert classify(60, THRESHOLD['LUMBARLORDOSIS']) == 'hyperlordosis'

def test_classify_cervicallordosis():
    assert classify(19.9, THRESHOLD['CERVICALLORDOSIS']) == 'hypolordosis'
    assert classify(20, THRESHOLD['CERVICALLORDOSIS']) == 'normal'
    assert classify(39.9, THRESHOLD['CERVICALLORDOSIS']) == 'normal'
    assert classify(40, THRESHOLD['CERVICALLORDOSIS']) == 'hyperlordosis'
    assert classify(70, THRESHOLD['CERVICALLORDOSIS']) == 'hyperlordosis'

def test_get_angle(monkeypatch):
    answers = iter(['abc', '200', '30'])
    monkeypatch.setattr('builtins.input', lambda _: next(answers))
    assert get_angle('angle? ') == 30.0

    

