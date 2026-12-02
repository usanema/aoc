INIT_STEP = "r"

def cal_distance_matrix():
    colors = ["r", "o", "y", "g", "b", "v"]
    dist = {}
    for i in range(6):
        f = colors[i]
        for j in range(6):
            s = colors[j]
            dist[f + s] = 6 - (i - j) % 6
    return dist


def rearrange(signs) -> str:
    col_counts = {}
    new_signs = ""
    color_ordered = ["r", "v", "b", "g", "y", "o"]
    for sign in signs:
        col_counts[sign] = col_counts.get(sign, 0) + 1
    for col in color_ordered:
        new_signs = new_signs + col * col_counts.get(col, 0)
    print(new_signs)
    return new_signs


def cal_distance(sings_to) -> int:
    distance = 0
    prev = INIT_STEP
    for sign in sings_to:
        curr = sign.strip()
        distance += dm[prev + curr]
        prev = curr
    return distance


dm = cal_distance_matrix()
with open("input.txt", "r") as file:
    signs = file.read()
    print(cal_distance(signs))

    most_efficient_way = rearrange(signs)
    print(cal_distance(most_efficient_way))

