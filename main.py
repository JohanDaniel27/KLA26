import json
import math
import sys

def m1(file):
    with open(f"/home/cslinux/KLA26/Milestone1/{file}", "r") as f:
        data = json.load(f)

    sides = [d['side'] for d in data]
    care_area = [d['care_areas'] for d in data]
    

# diff approach

    # for c,s in zip(care_area,sides):
    #     centres = []
    #     for care in c:
    #         x,y,w,h = care[0],care[1],care[2],care[3]
    #         dx = 1.5*s
    #         dy = math.sqrt(3)*s
    #         c = 0
    #         while True:
    #             cx = x + c*dx + 1.5*s
    #             if cx+s >  x + w:
    #                 break
    #             r = 0
    #             y_o = dy/2 if c%2 == 1 else 0
    #             while True:
    #                 cy = y + dy/2 + r + y_o
    #                 if cy + dy/2 > h+y :
    #                     break
    #                 centres.append([round(cx,6),round(cy,6)])
    #                 r += 1
    #             c += 1
    #         all_centres.append(centres)

# different approach
    # all_centres = []

    # for c, s in zip(care_area,sides):
    #     centres = []
    #     h_hex = 3**0.5*s
        
    #     for care in c:
    #         x,y,w,h = care[0],care[1],care[2],care[3]
    #         col = 0
    #         while True:
    #             cx = x+0.5*s + col*1.5*s
    #             if col > 0 and (cx-s) >= (x+w):
    #                 break
    #             if col % 2 == 0:
    #                 cy = y+0.5*h_hex
    #                 while (cy-0.5*h_hex) < (y+h):
    #                     centres.append([round(cx,6),round(cy,6)])
    #                     cy += h_hex
    #             else:
    #                 cy = y
    #                 while (cy-0.5*h_hex) < (y+h):
    #                     centres.append([round(cx,6),round(cy,6)])
    #                     cy += h_hex
    #             col += 1

                
    #     all_centres.append(centres)

    # print(all_centres[0])
    # return all_centres

    def check_overlap(cx,cy,r,rx,ry,rw,rh):
        h = math.sqrt(3)/2*r
        if cx + r <= rx or cx - r >= (rx + rw) or cy + h <= ry or cy - h >= (ry+rh):
            return False
        if rx <= cx <= rx+rw and ry <=cy<=ry+rh:
            return True
        return True

    def rect_per_hex(rects,radius):
        dx = 1.5 * radius
        dy = math.sqrt(3)*radius
        half_h = dy / 2.0

        o_x = min(r[0] for r in rects)
        o_y = min(r[1] for r in rects)

        u = set()

        for rx,ry,rw,rh in rects:
            c_s = math.floor((rx - o_x - radius) / dx)
            c_e = math.ceil((rx + rw - o_x + radius) / dx)

            for col in range(c_s,c_e+1):
                cx = o_x +col*dx
                if cx + radius <=rx or cx-radius >= rx+rw:
                    continue

                y_o = half_h if (col % 2 != 0) else 0.0
                r_s = math.floor((ry-o_y - half_h - y_o) / dy)
                r_e = math.ceil((ry + rh - o_y + half_h - y_o) / dy)

                for row in range(r_s, r_e + 1):
                    cy = o_y + row*dy + y_o
                    if check_overlap(cx,cy,radius,rx,ry,rw,rh):
                        u.add((col, row))

        result = []
        for col, row in u:
            cx = o_x + col * dx
            y_o = half_h if (col % 2 != 0) else 0.0
            cy = o_y + row * dy + y_o
            result.append([round(cx, 6), round(cy, 6)])

        return result

    all_centre = []
    for s,c in zip(sides,care_area):
        all_centre.append(rect_per_hex(c,s))
    return all_centre

if __name__ == "__main__":
    centre = m1(sys.argv[1])
    json_str = json.dumps(centre,indent=4)
    with open("output.json","w") as f:
        f.write(json_str)

