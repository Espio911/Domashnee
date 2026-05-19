class CipherMaster:
    alphabet = 'абвгдеёжзийклмнопрстуфхцчшщъыьэюя'

    def process_text(self, text, shift, is_encrypt):
        text = text.lower()
        if is_encrypt == False:
            shift = -shift
        new_text = ""
        for c in text:
            if c in self.alphabet:
                new_text += self.alphabet[(self.alphabet.find(c) + shift)  % 33]
            else:
                new_text += c
        return new_text


cipher_master = CipherMaster()

print(cipher_master.process_text(
    text='Однажды ревьюер принял проект с первого раза, с тех пор я его боюсь',
    shift=2,
    is_encrypt=True
))

print(cipher_master.process_text(
    text='Олебэи яфвнэ мроплж сэжи — э пэй рдв злййвкпш лп нвящывнэ',
    shift=-3,
    is_encrypt=False
))