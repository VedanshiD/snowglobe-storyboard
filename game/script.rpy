define y = Character("You")
image janitor_cart = "images/janitor_cart.png"
image pic_frame = "images/pic_frame.png"
image trash_can = "images/trash_can.png"

transform bg_zoom:
    truecenter
    zoom 0.65
define blink = Fade(0.05, 0.4, 0.1, color="#000")
image bg black = Solid("#000")

screen floor2_search_screen:
    imagebutton:
        idle "janitor_cart.png"
        hover "janitor_cart.png"
        at Transform(zoom=0.5,xalign=0.13,yalign=0.95)
        focus_mask True
        action Call("inspect_janitor_cart")
    add "pic_frame.png":
        xalign 0.5
        yalign 0.95
    add "trash_can.png":
        xalign 0.95
        yalign 0.95
label start:
    "--OUT OF SERVICE--\n A interactive horror visual novel"
    "YOU WAKE UP IN AN ELEVATOR AND YOUR MEMORY IS COMPLETELY FOGGY.    YOUR VISION SEEMS TO BE SHIFTING, AND YOUR HEAD IS THROBBING WITH PAIN."

label scene1:
    scene bg inelevator at bg_zoom with fade
    scene bg inelevator at bg_zoom with blink
    scene bg inelevator at bg_zoom with blink
    "YOU BLINK AS YOUR VISION SLOWLY COMES INTO FOCUS WHILE THE OVERHEAD LIGHTS ABOVE YOU FLICKER"
    y "where am i...? oh god, is that blood?"
    "{font=DejavuSans.ttf} ⊥⋏⫑⋂⊏⋌ ⊥⨀ ⫑⨀⩪ =⋌⨀⩞⊏⊏⊥ {/font}"
    y "huh? i have no idea what that language is... i feel like i should know it, but i don't. my head hurts so much."
    "..." with hpunch
    y "what the...? what the hell was that?"
    
    menu:
        "FLOOR 1":
            jump floor1
        "FLOOR 2":
            jump floor2
        "FLOOR 3":
            jump floor3
        "FLOOR 4":
            jump floor4
        "FLOOR 5":
            jump floor5

label floor1:
    scene bg floor1 at bg_zoom with fade
    y "what's that smell?"
    show bg floor1:
        linear 3.0 blur 16
    y "I don't feel too well...I think I'm gonna pass out."
    show bg floor1:
        linear 3.0 blur 25
    y "seems like there is some kind of harmful gas here...I need to get out of here quickly"
    scene bg black with fade
    "TOO LATE."
    menu:
        "try again":
            jump scene1
    return

label floor2:
    scene bg floor2 at bg_zoom with fade
    y "well...this room is a lot less creepy. But I don't think I should stay here for too long. I feel like something is watching me."
    y "Maybe there's something in this room that can help me get out of here...?"
    "CLICK OBJECTS TO SEARCH THEM"
    call screen floor2_search_screen
    return
label inspect_janitor_cart:
    y "eww! a dirty sock! Nasty. I don't want to touch it for a second longer."
    return

label floor3:
    y "FLOOR 3"
    return

label floor4:
    y "FLOOR 4"
    return

label floor5:
    y "FLOOR 5"
    return