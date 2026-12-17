SCOLIOSIS = [
    (10, 'normal'),
    (25, 'mild'),
    (40, 'moderate'),
    (float('inf'), 'severe')
]

LUMBARLORDOSIS = [
    (40, 'hypolordosis'),
    (60, 'normal'),
    (float('inf'), 'hyperlordosis')
]

CERVICALLORDOSIS = [
    (20, 'hypolordosis'),
    (40, 'normal'),
    (float('inf'), 'hyperlordosis')
]

KYPHOSIS = [
    (20, 'hypokyphosis'),
    (45, 'normal'),
    (float('inf'), 'hyperkyphosis')
]

THRESHOLD = {
    'SCOLIOSIS': SCOLIOSIS,
    'LUMBARLORDOSIS': LUMBARLORDOSIS,
    'CERVICALLORDOSIS': CERVICALLORDOSIS,
    'KYPHOSIS': KYPHOSIS
    }

def main():
    while True:
        anomaly = input('which abnormality do you want to identify (SCOLIOSIS, LUMBARLORDOSIS, CERVICALLORDOSIS, KYPHOSIS)? ').strip().upper()
        if not anomaly in THRESHOLD:
            continue
        else:
            break

    angle = get_angle(f'what is the angle of {anomaly}? ')
    result = classify(angle, THRESHOLD[anomaly])
    print(f'{anomaly} at {angle} degrees is {result}')
    print('notice: this tool is for screening purposes only and is not a medical diagnosis. please consult a qualified healthcare professional.')
    

def get_angle(prompt):
    while True:
        try:
            angle = float(input(prompt))
            if not is_valid_angle(angle):
                print('invalid angle')
                continue
        except ValueError:
            print('invalid angle')
            continue
        else:
            return angle 

def classify(angle, threshold):
    for limit, label in threshold:
        if limit > angle:
            return label

def is_valid_angle(n):
    return 0 <= n <= 180


if __name__ == '__main__':
    main()




        

