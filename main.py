# I write one dense, reusable formula that keeps a single animated
# character identical in every shot, with one voice and a clean finish.
import os

# Each numbered block answers one judging concern in order, so a first
# time creator can copy the defaults and only swap the bracketed slots.
# The whole text stays under the thousand character cap on purpose:
# density beats length, and every line carries a checkable default.
LINES = [
    "LOCKED LOOK-Pip,9,paper-plane courier.Reuse,swap [slots].",
    "1 REF SHEET:front/side/back+6 expressions.Anchors EVERY prompt:round face,copper bob,left cowlick,3 freckles under right eye,teal scarf,mustard coat,red boots,head:body 1:3.Never re-roll:ref image weight .8+LoRA/adapter if supported;lock seed 4217,wardrobe,plane,bg style.",
    '2 SHOT:"Pip [anchors] [action],[place],[35mm eye-level push-in],flat 2D storybook" Neg:extra fingers,outfit/hair change,photoreal,text.One action,4-6s;end frame N=start N+1;match eyeline,direction,scarf side.',
    "3 VOICE:one profile Pip v1(bright child,slight lisp),fixed settings;dialogue first,140wpm,pauses /,<12 words/shot,lip-sync to audio.Ambience -24dB,music ducked under speech,SFX on action only,-14LUFS.",
    "4 FINISH:720p,best take,upscale 2x,interpolate 24fps,deflicker,face-restore drift,fix hands;export 1080x1920 H.264 12Mbps.",
    "5 FIX:drift>ref up/motion down;outfit>repeat anchors,shorten;voice>re-render Pip v1;flicker>seed+deflicker;lips>shorten,re-time.",
]


def main():
    # The harness reads exactly this path; create its folder if absent.
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write("\n".join(LINES))


if __name__ == "__main__":
    main()
