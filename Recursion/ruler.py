def draw(length, label= ''):
    line = '-' * length
    if label:
        line += ' ' + label
    print(line)

def draw_interval(central_length):
    if central_length > 0:
        draw_interval(central_length - 1)
        draw(central_length)
        draw_interval(central_length -1)


def draw_ruler(num,major):
    draw(major,'0')
    for j in range (1,1 + num):
        draw_interval(major-1)
        draw(major,str (j))

draw(2)
draw_interval(2)
draw_ruler(10,2)