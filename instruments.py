from pyscript import document, when  # type: ignore
from js import window  # type: ignore

class Instrument:
    def __init__(self):
        self.sound_text = ""
        self.display_text = ""

    def make_noise(self):
        if self.sound_text:
            utterance = window.SpeechSynthesisUtterance.new(self.sound_text)
            utterance.lang = "th-TH"
            window.speechSynthesis.speak(utterance)
        return self.display_text


class Guitar(Instrument):
    def __init__(self):
        super().__init__()
        self.sound_text = "ตึง แกร๊ง ติ๊ง"
        self.display_text = "🎸 กีตาร์กำลังดีด!"


class Piano(Instrument):
    def __init__(self):
        super().__init__()
        self.sound_text = "ติ๊ง ต่อง ติ๊ง"
        self.display_text = "🎹 เปียโนกำลังเล่น!"


class Drum(Instrument):
    def __init__(self):
        super().__init__()
        self.sound_text = "ตุ้ม ตุ้ม ปั้ง"
        self.display_text = "🥁 กลองกำลังตี!"


class Flute(Instrument):
    def __init__(self):
        super().__init__()
        self.sound_text = "ฟิ้ว ฟิ้ว วิ้ว"
        self.display_text = "🪈 ขลุ่ยกำลังเป่า!"


@when("click", "#btn_sound")
def play_sound(event):
    choice = document.getElementById("instruments_selector").value
    instrument = None

    if choice == "guitar":
        instrument = Guitar()
    elif choice == "piano":
        instrument = Piano()
    elif choice == "drum":
        instrument = Drum()
    elif choice == "flute":
        instrument = Flute()

    if instrument:
        text = instrument.make_noise()
        document.getElementById("output").innerText = text
