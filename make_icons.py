# Draws the app icon (white car, rising sun, saffron background) in the sizes phones need.
import cairocffi as cairo, math
def draw(S, path):
    s=cairo.ImageSurface(cairo.FORMAT_ARGB32,S,S); c=cairo.Context(s); c.scale(S/512,S/512)
    # full-bleed background (phones round the corners themselves)
    g=cairo.LinearGradient(0,0,0,512); g.add_color_stop_rgb(0,0xF0/255,0xB0/255,0x4A/255); g.add_color_stop_rgb(1,0xD2/255,0x82/255,0x1C/255)
    c.rectangle(0,0,512,512); c.set_source(g); c.fill()
    # rising sun behind the car
    c.arc(256,262,118,math.pi,2*math.pi); c.close_path(); c.set_source_rgb(0xF6/255,0xD8/255,0x6A/255); c.fill()
    for i in range(7):
        a=math.pi+math.pi*(i+0.5)/7
        c.move_to(256+138*math.cos(a),262+138*math.sin(a)); c.line_to(256+170*math.cos(a),262+170*math.sin(a))
    c.set_line_width(16); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_source_rgb(1,0.93,0.7); c.stroke()
    # car, front view, white
    W=(1,1,1)
    def rr(x,y,w,h,r):
        c.new_sub_path(); c.arc(x+w-r,y+r,r,-math.pi/2,0); c.arc(x+w-r,y+h-r,r,0,math.pi/2); c.arc(x+r,y+h-r,r,math.pi/2,math.pi); c.arc(x+r,y+r,r,math.pi,1.5*math.pi); c.close_path()
    # roof/windshield frame
    c.move_to(178,262); c.line_to(198,196); c.curve_to(203,182,212,176,226,176); c.line_to(286,176); c.curve_to(300,176,309,182,314,196); c.line_to(334,262); c.close_path(); c.set_source_rgb(*W); c.fill()
    # windshield glass
    c.move_to(196,256); c.line_to(212,204); c.curve_to(215,196,220,193,228,193); c.line_to(284,193); c.curve_to(292,193,297,196,300,204); c.line_to(316,256); c.close_path(); c.set_source_rgb(0x23/255,0x23/255,0x23/255); c.fill()
    # body
    rr(138,250,236,92,30); c.set_source_rgb(*W); c.fill()
    # wheels
    rr(158,326,44,46,12); rr(310,326,44,46,12); c.set_source_rgb(0x23/255,0x23/255,0x23/255); c.fill()
    # headlights
    for x in (186,326): c.arc(x,292,17,0,2*math.pi); c.set_source_rgb(0xF2/255,0xCF/255,0x4E/255); c.fill()
    # grille
    rr(222,300,68,14,7); c.set_source_rgb(0xD9/255,0x8A/255,0x22/255); c.fill()
    # road line
    c.set_source_rgb(1,1,1); c.set_line_width(10)
    for x0 in (96,226,356): c.move_to(x0,410); c.line_to(x0+60,410)
    c.stroke()
    s.write_to_png(path)
for n in (512,192,180,32): draw(n, f'site/icon-{n}.png')
