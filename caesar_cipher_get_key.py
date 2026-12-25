# 14. as part of their enrollment efforts to combat against cyber terrorism, the CIA is assembling a team of software vulnrability engineers
# for their digital defence program to join their cyber security divion
# you are one of the hackers selected to participate in a recruitment evaluation, your assessment is as follows

# write a program that brute force attacks a scrammbled message that was encrypted using a standard caesar cipher
# the cipher is not case sensitive - i.e. upper case and lower case alphabets use the same shift, and
# doesn't encode numbers, special characters or spaces - i.e. they are the same value when encoded and / or decoded


# EXAMPLE

# Input:
# ------
# message = "khoor"

# Expected Output:
# ----------------
# key = 3
# decrypted_message = "hello"

# using the key we can decrypt all other messages sent over the line,
# or encrypt any decoy messages that we may need to send as well

# for key = 3
# new_encrypted_message = "jrrgebh" -> new_decrypted_message = "goodbye"
# new_message = "lift off" -> scrambled_message = "oliw rii"



# BONUS:

# intercept all messages and replace sensitive internal details with incorrect information (make up your own, they should be believable), such as names, addresses, passwords, research projects etc
# capture and store any important enemy details such as names, dates, times and locations of scheduled meetings etc so that we can bug the area ahead of time and send in an undercover agent if need be
# create an email sender and receiver to emulate the operation of your interceptor for the provided list of messages
# create a cli program that allows the user to choose options from a menu to either encode, decode or attack a message using a standard caesar cipher


# ASSUMPTIONS:
# ------------

# all emails are in proper grammar and always contain more than 5 words in them
# the messages never start a sentence with any keyword
# there are never any keywords next to each other
# only names (people, addresses, weapons) are capitalized
# project names are in full upper case
# passwords are in single quotes
# the only numbers in the email are dates, phone numbers, times and coordinates
# times are in the form 13:42 (no AM or PM required)

# list of CIA secrets to look out for
# ------------------------------------

# Dr Rupert Graham
# Anti-Matter Coil Gun
# -26.32lat, 28.64lon
# Project 34 Memphis
# opntf-rtyjbhRD1IUKJDSR9372pQcLK_MuiYH

# Enemy emails
# ------------

# Ng 43 Cvar Ubyybj Ebnq, gur svyrf pbaarpgrq gb OYNPX BALK ner fpurqhyrq sbe genafsre ng 18:45 gbzbeebj. Gur rapelcgvba xrlf ner vapyhqrq jvgu gur Cebwrpg 34 Zrzcuvf qbphzragngvba.
# Gur hahfhny npgvivgl ng -26.32yng, 28.64yba ercbegrq ol gur ntrag fgngvbarq ng 18 Erqjbbq Fgerrg znl vaibyir gur Zntargvp Qvfehcgbe. Shegure nanylfvf vf arrqrq gb pbasvez guvf pbaarpgvba.
# Ol 21:00 gbavtug, nyy ergevriny rssbegf eryngrq gb CEBWRPG UREZRF zhfg or svanyvmrq ng 12 Flpnzber Nirahr. Gur cnffjbeq 'bcags-eglwouEQ1VHXWQFE9372cDpYX_ZhvLU' unf orra vffhrq gb gur grnz sbe npprff.
# Fheirvyynapr pbaqhpgrq ng 25 Uvyygbc Ynar vaqvpngrf n cbgragvny pbzcebzvfr bs qngn pbaarpgrq gb OYNPX BALK qhevat bcrengvbaf fpurqhyrq sbe Sevqnl 19:30. Nqqvgvbany vafvtug sebz Qe Ehcreg Tenunz unf orra erdhrfgrq.
# Fuvczrag qrgnvyf fhttrfg gur Zntargvp Qvfehcgbe jvyy or genafcbegrq gb 31 Bnxjbbq Greenpr ba Qrprzore 13gu ng 8:45. Erprag svaqvatf sebz Cebwrpg 34 Zrzcuvf inyvqngr guvf gvzryvar.
# Vagreprcgrq pbzzhavpngvbaf sebz 52 Ryzjbbq Qevir erirny n cynaarq PVN bcrengvba vaibyivat CEBWRPG UREZRF. Qrgnvyf ertneqvat gur Nagv-znggre pbvy tha erznva fcnefr ohg pevgvpny sbe shegure cynaavat.
# Qrcyblzrag bs nffrgf sbe OYNPX BALK ng 63 Jvyybj Oraq vf pbasvezrq sbe 22:15 ba Wnahnel 7gu. Hcqngrq vagry sebz -26.32yng, 28.64yba unf fhttrfgrq nqwhfgzragf gb gur vavgvny fpurqhyr.
# Genafcbegngvba neenatrzragf sbe gur Zntargvp Qvfehcgbe gb 97 Ovepujbbq Ynar ner frg sbe pbzcyrgvba orsber Zbaqnl 16:30. N oevrsvat sebz Qe Ehcreg Tenunz jvyy sbyybj gur qryvirel.
# Ercbegf sebz 19 Zncyr Perfprag vaqvpngr hanhgubevmrq npprff nggrzcgf gnetrgvat CEBWRPG UREZRF-eryngrq flfgrzf nebhaq 1:00. N cbgragvny pbzcebzvfr bs gur cnffjbeq 'bcags-eglwouEQ1VHXWQFE9372cDpYX_ZhvLU' vf orvat vairfgvtngrq.
# Ng 17:20, pbasvezngvba bs qngn rksvygengvba sebz 47 Prqne Evqtr uvtuyvtugrq OYNPX BALK'f ihyarenovyvgl. Vzzrqvngr fnsrthneqvat bs Cebwrpg 34 Zrzcuvf-eryngrq nffrgf vf nqivfrq gb cerirag shegure yrnxf.

# ******************************************************************************************************************************************************

from spellchecker import SpellChecker
import random as r
import time

def shift_in_range(index, shift, max_shift):

	position = index

	if shift >= 0:

		while position >= max_shift:

			position -= max_shift

	else:

		while position < 0:

			position += max_shift

	return position

def decrypt(cipher, shift):
	
	vocabulary = "abcdefghijklmnopqrstuvwxyz"	
	max_shift = len(vocabulary)
	decrypted = ""

	for char in cipher:
		
		if char.lower() in vocabulary:

			for i in range(max_shift):
				
				if char.lower() == vocabulary[i]:
				
					index = i - shift
					position = shift_in_range(index, shift, max_shift)

					if char == char.upper():
						
						decrypted += vocabulary[position].upper()
					
					else:

						decrypted += vocabulary[position]
					
					break
		else:

			decrypted += char

	return decrypted

def encrypt(message, shift):
	
	vocabulary = "abcdefghijklmnopqrstuvwxyz"	
	max_shift = len(vocabulary)
	encrypted = ""

	for char in message:

		if char.lower() in vocabulary:

			for i in range(max_shift):
				
				if char.lower() == vocabulary[i]:
				
					index = i + shift
					position = shift_in_range(index, shift, max_shift)

					if char == char.upper():

						encrypted += vocabulary[position].upper()

					else:
						
						encrypted += vocabulary[position]
					
					break

		else:

			encrypted += char

	return encrypted

def clean_up_words(decrypted):

	symbols = "!@#$%^&*()_+}{][|;':,./><?\\1234567890-="

	for s in symbols:
		
		if s in decrypted:

			decrypted = decrypted.replace(s, "")

	return decrypted

def count_english_words(decrypted):
	
	counter = 0
	spell = SpellChecker()
	list_of_decrypted = decrypted.split(" ")

	for word in list_of_decrypted:

		if word in spell:

			counter += 1

	return counter, list_of_decrypted

def get_key_of_cipher(cipher):

	letters = "abcdefghijklmnopqrstuvwxyz"
	shift = 0

	for i in range(len(letters)):

		decrypted = decrypt(cipher, shift)
		decrypted = clean_up_words(decrypted)
		counter, list_of_decrypted = count_english_words(decrypted)

		if counter >= len(list_of_decrypted) // 2:

			break

		else:

			shift += 1

	if shift == 26:

		print("This is not an english sentence")

	return shift



x = "khoor, zruog! Krz duh brx?"
# x = "khoor, zruqog! Ksz aewh bqwx?"
# x = "hello, world!"
# key = get_key_of_cipher(x)
# print(key)

# s = SpellChecker()
# x = ['czggj', 'rjmigy', 'kr', 'soz', 'tip']

# for y in x:

# 	if y in s:

# 		print(y)
# x = "k"
# y = 26
# d = decrypt(x, y)
# print(d)
# a b c d e f g h i j k  l  m  n  o  p  q  r  s  t  u  v  w  x  y  z
# 0 1 2 3 4 5 6 7 8 9 10 11 12 13 14 15 16 17 18 19 20 21 22 23 24 25
def replace_important_secrets(info, decrypted):

	new_message = decrypted

	for key, value in info.items():

		if key in new_message:

			new_message = new_message.replace(key, value)

	return new_message

def protect_sensitive_info(list_of_emails):

	info = {"Dr Rupert Graham": "Dr Richard Hendrix", "Anti-Matter Coil Gun": "Flame-Throwing Pistol", "-26.32lat, 28.64lon": "17.42lat, -22.12lon", "Project 34 Memphis": "Mission 22 Mississipi", "opntf-rtyjbhRD1IUKJDSR9372pQcLK_MuiYH": "fhugrh-fekajjdh528nnAHSYjfhrf"}
	shift_of_ciphers = []
	decrypted_original_ciper = []
	decrypted_changed_cipher = []
	encrypted_changed_message = []

	for cipher in list_of_emails:

		shift = get_key_of_cipher(cipher)
		shift_of_ciphers.append(shift)
		decrypted = decrypt(cipher, shift)
		decrypted_original_ciper.append(decrypted)
		new_message = replace_important_secrets(info, decrypted)		
		decrypted_changed_cipher.append(new_message)
		new_encrypted = encrypt(new_message, shift)
		encrypted_changed_message.append(new_encrypted)

	return shift_of_ciphers, decrypted_original_ciper, decrypted_changed_cipher, encrypted_changed_message

# x = "khoor, uxshuw! Krz duh brx?"
# x = "Ng 43 Cvar Ubyybj Ebnq, gur svyrf pbaarpgrq gb OYNPX BALK ner fpurqhyrq sbe genafsre ng 18:45 gbzbeebj. Gur rapelcgvba xrlf ner vapyhqrq jvgu gur Cebwrpg 34 Zrzcuvf qbphzragngvba. Gur hahfhny npgvivgl ng -26.32yng, 28.64yba ercbegrq ol gur ntrag fgngvbarq ng 18 Erqjbbq Fgerrg znl vaibyir gur Zntargvp Qvfehcgbe. Shegure nanylfvf vf arrqrq gb pbasvez guvf pbaarpgvba. Ol 21:00 gbavtug, nyy ergevriny rssbegf eryngrq gb CEBWRPG UREZRF zhfg or svanyvmrq ng 12 Flpnzber Nirahr. Gur cnffjbeq 'bcags-eglwouEQ1VHXWQFE9372cDpYX_ZhvLU' unf orra vffhrq gb gur grnz sbe npprff. Fheirvyynapr pbaqhpgrq ng 25 Uvyygbc Ynar vaqvpngrf n cbgragvny pbzcebzvfr bs qngn pbaarpgrq gb OYNPX BALK qhevat bcrengvbaf fpurqhyrq sbe Sevqnl 19:30. Nqqvgvbany vafvtug sebz Qe Ehcreg Tenunz unf orra erdhrfgrq. Fuvczrag qrgnvyf fhttrfg gur Zntargvp Qvfehcgbe jvyy or genafcbegrq gb 31 Bnxjbbq Greenpr ba Qrprzore 13gu ng 8:45. Erprag svaqvatf sebz Cebwrpg 34 Zrzcuvf inyvqngr guvf gvzryvar. Vagreprcgrq pbzzhavpngvbaf sebz 52 Ryzjbbq Qevir erirny n cynaarq PVN bcrengvba vaibyivat CEBWRPG UREZRF. Qrgnvyf ertneqvat gur Nagv-znggre pbvy tha erznva fcnefr ohg pevgvpny sbe shegure cynaavat. Qrcyblzrag bs nffrgf sbe OYNPX BALK ng 63 Jvyybj Oraq vf pbasvezrq sbe 22:15 ba Wnahnel 7gu. Hcqngrq vagry sebz -26.32yng, 28.64yba unf fhttrfgrq nqwhfgzragf gb gur vavgvny fpurqhyr. Genafcbegngvba neenatrzragf sbe gur Zntargvp Qvfehcgbe gb 97 Ovepujbbq Ynar ner frg sbe pbzcyrgvba orsber Zbaqnl 16:30. N oevrsvat sebz Qe Ehcreg Tenunz jvyy sbyybj gur qryvirel. Ercbegf sebz 19 Zncyr Perfprag vaqvpngr hanhgubevmrq npprff nggrzcgf gnetrgvat CEBWRPG UREZRF-eryngrq flfgrzf nebhaq 1:00. N cbgragvny pbzcebzvfr bs gur cnffjbeq 'bcags-eglwouEQ1VHXWQFE9372cDpYX_ZhvLU' vf orvat vairfgvtngrq. Ng 17:20, pbasvezngvba bs qngn rksvygengvba sebz 47 Prqne Evqtr uvtuyvtugrq OYNPX BALK'f ihyarenovyvgl. Vzzrqvngr fnsrthneqvat bs Cebwrpg 34 Zrzcuvf-eryngrq nffrgf vf nqivfrq gb cerirag shegure yrnxf."
# x = ["Ng 43 Cvar Ubyybj Ebnq, gur svyrf pbaarpgrq gb OYNPX BALK ner fpurqhyrq sbe genafsre ng 18:45 gbzbeebj. Gur rapelcgvba xrlf ner vapyhqrq jvgu gur Cebwrpg 34 Zrzcuvf qbphzragngvba.", "Gur hahfhny npgvivgl ng -26.32yng, 28.64yba ercbegrq ol gur ntrag fgngvbarq ng 18 Erqjbbq Fgerrg znl vaibyir gur Zntargvp Qvfehcgbe. Shegure nanylfvf vf arrqrq gb pbasvez guvf pbaarpgvba.", "Ol 21:00 gbavtug, nyy ergevriny rssbegf eryngrq gb CEBWRPG UREZRF zhfg or svanyvmrq ng 12 Flpnzber Nirahr. Gur cnffjbeq 'bcags-eglwouEQ1VHXWQFE9372cDpYX_ZhvLU' unf orra vffhrq gb gur grnz sbe npprff.", "Fheirvyynapr pbaqhpgrq ng 25 Uvyygbc Ynar vaqvpngrf n cbgragvny pbzcebzvfr bs qngn pbaarpgrq gb OYNPX BALK qhevat bcrengvbaf fpurqhyrq sbe Sevqnl 19:30. Nqqvgvbany vafvtug sebz Qe Ehcreg Tenunz unf orra erdhrfgrq.", "Fuvczrag qrgnvyf fhttrfg gur Zntargvp Qvfehcgbe jvyy or genafcbegrq gb 31 Bnxjbbq Greenpr ba Qrprzore 13gu ng 8:45. Erprag svaqvatf sebz Cebwrpg 34 Zrzcuvf inyvqngr guvf gvzryvar.", "Vagreprcgrq pbzzhavpngvbaf sebz 52 Ryzjbbq Qevir erirny n cynaarq PVN bcrengvba vaibyivat CEBWRPG UREZRF. Qrgnvyf ertneqvat gur Nagv-znggre pbvy tha erznva fcnefr ohg pevgvpny sbe shegure cynaavat.", "Qrcyblzrag bs nffrgf sbe OYNPX BALK ng 63 Jvyybj Oraq vf pbasvezrq sbe 22:15 ba Wnahnel 7gu. Hcqngrq vagry sebz -26.32yng, 28.64yba unf fhttrfgrq nqwhfgzragf gb gur vavgvny fpurqhyr.", "Genafcbegngvba neenatrzragf sbe gur Zntargvp Qvfehcgbe gb 97 Ovepujbbq Ynar ner frg sbe pbzcyrgvba orsber Zbaqnl 16:30. N oevrsvat sebz Qe Ehcreg Tenunz jvyy sbyybj gur qryvirel.", "Ercbegf sebz 19 Zncyr Perfprag vaqvpngr hanhgubevmrq npprff nggrzcgf gnetrgvat CEBWRPG UREZRF-eryngrq flfgrzf nebhaq 1:00. N cbgragvny pbzcebzvfr bs gur cnffjbeq 'bcags-eglwouEQ1VHXWQFE9372cDpYX_ZhvLU' vf orvat vairfgvtngrq.", "Ng 17:20, pbasvezngvba bs qngn rksvygengvba sebz 47 Prqne Evqtr uvtuyvtugrq OYNPX BALK'f ihyarenovyvgl. Vzzrqvngr fnsrthneqvat bs Cebwrpg 34 Zrzcuvf-eryngrq nffrgf vf nqivfrq gb cerirag shegure yrnxf."]
# a, b, c, d = protect_sensitive_info(x)
# print(len(a))
# print(len(b))
# print(len(c))
# print(len(d))
def clean_up_unwanted_symbols(decrypted):

	symbols = "!@#$%^&*()+}{][|;\",/><?\\="

	for s in symbols:
		
		if s in decrypted:

			decrypted = decrypted.replace(s, "")

	return decrypted

def redact(decrypted):

	info = ["Dr Rupert Graham", "Anti-Matter Coil Gun", "-26.32lat, 28.64lon", "Project 34 Memphis", "'opntf-rtyjbhRD1IUKJDSR9372pQcLK_MuiYH'"]
	redacted = decrypted
	
	for keyword in info:

		if keyword in decrypted:

			redacted = decrypted.replace(keyword, "")

	return redacted


def remove_first_word(sentences):

	list_of_cleaned_emails = []

	for i in range(len(sentences)):

		without_first_word = ""
		sentence = sentences[i]
		words = sentence.split(" ")

		for j in range(len(words)):

			word = words[j]

			if j > 0 and word != "":

				without_first_word += word + " "

		list_of_cleaned_emails.append(without_first_word.strip())

	return list_of_cleaned_emails

def store_useful_enemy_words(cipher):

	shift = get_key_of_cipher(cipher)
	decrypted = decrypt(cipher, shift)
	decrypted = clean_up_unwanted_symbols(decrypted)
	redacted = redact(decrypted)
	useful_words = []
	list_of_cleaned_emails = []
	sentences = redacted.split(". ")
	list_of_cleaned_emails = remove_first_word(sentences)

	for i in range(len(list_of_cleaned_emails)):

		cleaned_sentence = list_of_cleaned_emails[i].split(" ")
		grouped = ""

		for j in range(len(cleaned_sentence)):

			word = cleaned_sentence[j]

			if word == word.title() or word == word.upper() or word[0] == "'" or word[0].isdigit() or (word[0] == "-" and word[1].isdigit()):

				grouped += word + " "

			elif "-" in word and (word[0] != "'" or not word[0].isdigit() or word[0] == "-" and word[1].isdigit()):

				split_word = word.split("-")
				word = split_word[0]

				if word == word.title() or word == word.upper():

					grouped += word + " "

			elif word.count("'") == 1 and (not word[0].isdigit() or word[0] == "-" and word[1].isdigit()):

				split_word = word.split("'")
				word = split_word[0]

				if word == word.title() or word == word.upper():

					grouped += word + " "

			else:

				if grouped != "":

					useful_words.append(grouped.strip())
					grouped = ""

			if grouped != "" and word == cleaned_sentence[-1]:

				no_full_stop = grouped[:len(grouped) - 2]
				useful_words.append(no_full_stop.strip())

	return useful_words
# x = "Ng 17:20, pbasvezngvba bs qngn rksvygengvba sebz 47 Prqne Evqtr uvtuyvtugrq OYNPX BALK'f ihyarenovyvgl. Vzzrqvngr fnsrthneqvat bs Cebwrpg 34 Zrzcuvf-eryngrq nffrgf vf nqivfrq gb cerirag shegure yrnxf."
# x = "Gur hahfhny npgvivgl ng -26.32yng, 28.64yba ercbegrq ol gur ntrag fgngvbarq ng 18 Erqjbbq Fgerrg znl vaibyir gur Zntargvp Qvfehcgbe. Shegure nanylfvf vf arrqrq gb pbasvez guvf pbaarpgvba."
# x = "Fuvczrag qrgnvyf fhttrfg gur Zntargvp Qvfehcgbe jvyy or genafcbegrq gb 31 Bnxjbbq Greenpr ba Qrprzore 13gu ng 8:45. Erprag svaqvatf sebz Cebwrpg 34 Zrzcuvf inyvqngr guvf gvzryvar."
# x = "Ng 17:20, pbasvezngvba bs qngn rksvygengvba sebz 47 Prqne Evqtr uvtuyvtugrq OYNPX BALK'f ihyarenovyvgl. Vzzrqvngr fnsrthneqvat bs Cebwrpg 34 Zrzcuvf-eryngrq nffrgf vf nqivfrq gb cerirag shegure yrnxf."
# x = "Ng 43 Cvar Ubyybj Ebnq, gur svyrf pbaarpgrq gb OYNPX BALK ner fpurqhyrq sbe genafsre ng 18:45 gbzbeebj. Gur rapelcgvba xrlf ner vapyhqrq jvgu gur Cebwrpg 34 Zrzcuvf qbphzragngvba."
# x = "Vagreprcgrq pbzzhavpngvbaf sebz 52 Ryzjbbq Qevir erirny n cynaarq PVN bcrengvba vaibyivat CEBWRPG UREZRF. Qrgnvyf ertneqvat gur Nagv-Znggre Pbvy Tha erznva fcnefr ohg pevgvpny sbe shegure cynaavat."
# x = "Gur cnffjbeq 'bcags-eglwouEQ1VHXWQFE9372cDpYX_ZhvLU' unf orra vffhrq gb gur grnz sbe npprff. Fheirvyynapr pbaqhpgrq ng 25 Uvyygbc Ynar vaqvpngrf n cbgragvny pbzcebzvfr bs qngn pbaarpgrq gb OYNPX BALK qhevat bcrengvbaf fpurqhyrq sbe Sevqnl 19:30."
# z = decrypt(x, 13)
# print(z)
# y = store_useful_enemy_words(x)
# print(y)

def store_from_multiple_emails(list_of_emails):

	all_useful_words = []

	for email in list_of_emails:

		list_of_useful_words = store_useful_enemy_words(email)
		all_useful_words.append(list_of_useful_words)
	
	no_repeats_list = []

	for a_list in all_useful_words:

		for word in a_list:

			if word not in no_repeats_list and word != "":

				no_repeats_list.append(word)

	# print(no_repeats_list)
	# print(all_useful_words)

	return no_repeats_list

# x = ["Ng 43 Cvar Ubyybj Ebnq, gur svyrf pbaarpgrq gb OYNPX BALK ner fpurqhyrq sbe genafsre ng 18:45 gbzbeebj. Gur rapelcgvba xrlf ner vapyhqrq jvgu gur Cebwrpg 34 Zrzcuvf qbphzragngvba.", "Gur hahfhny npgvivgl ng -26.32yng, 28.64yba ercbegrq ol gur ntrag fgngvbarq ng 18 Erqjbbq Fgerrg znl vaibyir gur Zntargvp Qvfehcgbe. Shegure nanylfvf vf arrqrq gb pbasvez guvf pbaarpgvba.", "Ol 21:00 gbavtug, nyy ergevriny rssbegf eryngrq gb CEBWRPG UREZRF zhfg or svanyvmrq ng 12 Flpnzber Nirahr. Gur cnffjbeq 'bcags-eglwouEQ1VHXWQFE9372cDpYX_ZhvLU' unf orra vffhrq gb gur grnz sbe npprff.", "Fheirvyynapr pbaqhpgrq ng 25 Uvyygbc Ynar vaqvpngrf n cbgragvny pbzcebzvfr bs qngn pbaarpgrq gb OYNPX BALK qhevat bcrengvbaf fpurqhyrq sbe Sevqnl 19:30. Nqqvgvbany vafvtug sebz Qe Ehcreg Tenunz unf orra erdhrfgrq.", "Fuvczrag qrgnvyf fhttrfg gur Zntargvp Qvfehcgbe jvyy or genafcbegrq gb 31 Bnxjbbq Greenpr ba Qrprzore 13gu ng 8:45. Erprag svaqvatf sebz Cebwrpg 34 Zrzcuvf inyvqngr guvf gvzryvar.", "Vagreprcgrq pbzzhavpngvbaf sebz 52 Ryzjbbq Qevir erirny n cynaarq PVN bcrengvba vaibyivat CEBWRPG UREZRF. Qrgnvyf ertneqvat gur Nagv-Znggre Pbvy Tha erznva fcnefr ohg pevgvpny sbe shegure cynaavat.", "Qrcyblzrag bs nffrgf sbe OYNPX BALK ng 63 Jvyybj Oraq vf pbasvezrq sbe 22:15 ba Wnahnel 7gu. Hcqngrq vagry sebz -26.32yng, 28.64yba unf fhttrfgrq nqwhfgzragf gb gur vavgvny fpurqhyr.", "Genafcbegngvba neenatrzragf sbe gur Zntargvp Qvfehcgbe gb 97 Ovepujbbq Ynar ner frg sbe pbzcyrgvba orsber Zbaqnl 16:30. N oevrsvat sebz Qe Ehcreg Tenunz jvyy sbyybj gur qryvirel.", "Ercbegf sebz 19 Zncyr Perfprag vaqvpngr hanhgubevmrq npprff nggrzcgf gnetrgvat CEBWRPG UREZRF-eryngrq flfgrzf nebhaq 1:00. N cbgragvny pbzcebzvfr bs gur cnffjbeq 'bcags-eglwouEQ1VHXWQFE9372cDpYX_ZhvLU' vf orvat vairfgvtngrq.", "Ng 17:20, pbasvezngvba bs qngn rksvygengvba sebz 47 Prqne Evqtr uvtuyvtugrq OYNPX BALK'f ihyarenovyvgl. Vzzrqvngr fnsrthneqvat bs Cebwrpg 34 Zrzcuvf-eryngrq nffrgf vf nqivfrq gb cerirag shegure yrnxf."]
# y = store_from_multiple_emails(x)
# print(y)
# x = "Gur cnffjbeq 'bcags-eglwouEQ1VHXWQFE9372cDpYX_ZhvLU' unf orra vffhrq gb gur grnz sbe npprff. Fheirvyynapr pbaqhpgrq ng 25 Uvyygbc Ynar vaqvpngrf n cbgragvny pbzcebzvfr bs qngn pbaarpgrq gb OYNPX BALK qhevat bcrengvbaf fpurqhyrq sbe Sevqnl 19:30."

def send_email(message, sender, receiver):

	key = r.randint(1, 26)
	encrypted = encrypt(message, key)
	print(f"Sending message to {receiver}")
	return key, encrypted, sender, receiver

# x = "Hello friend"
# y = "ishaak@gmail.com"
# z = "salim@gmail.com"
# a, b, c, d = send_email(x, y, z)
# print(a)
# print(b)
# print(c)
# print(d)

def open_email(key, encrypted, sender, receiver):

	decrypted = decrypt(encrypted, key)
	print(f"Message received from {sender}:\n")
	print(decrypted)
	return decrypted, sender

# x, y = open_email(a, b, c, d)
# print(message)
# print(sender)

def transmit_email(encrypted, receiver, sender):

	print("\nReceived message")
	print("Generating key...")
	print("Encrypting message...")
	print(f"Sending your message to {receiver}:\n\n{encrypted}\n...")
	return encrypted, sender, receiver

# transmit_email(b, d, c)

def receive_email(key, sender, receiver, encrypted):

	decrypted = decrypt(encrypted, key)
	print("\nDecrypting message...")
	print(f"Received message from {sender}:\n\n{decrypted}")
	return sender, decrypted

# receive_email(a, c, d, b)


def interceptor(encrypted, sender, receiver):

	print("Intercepting email...")
	print("Finding key used...")
	info = {"Dr Rupert Graham": "Dr Richard Hendrix", "Anti-Matter Coil Gun": "Flame-Throwing Pistol", "-26.32lat, 28.64lon": "17.42lat, -22.12lon", "Project 34 Memphis": "Mission 22 Mississipi", "opntf-rtyjbhRD1IUKJDSR9372pQcLK_MuiYH": "fhugrh-fekajjdh528nnAHSYjfhrf"}
	shift = get_key_of_cipher(encrypted)
	decrypted = decrypt(encrypted, shift)
	new_message = replace_important_secrets(info, decrypted)		
	new_encrypted = encrypt(new_message, shift)
	enemy_words = store_useful_enemy_words(decrypted)
	print(f"\nThe key is:\n{shift}\n\n")
	print(f"The decrypted message is:\n{decrypted}\n\n")
	print(f"The redacted message is:\n{new_message}\n\n")
	print(f"The new redacted encrypted message is:\n{new_encrypted}\n\n")
	print(f"The keywords they used:\n")
	
	for word in enemy_words:

		print(word)

	return new_encrypted, sender, receiver, shift


def intercepted_message(encrypted, sender, receiver):

	encrypted, sender, receiver = transmit_email(encrypted, receiver, sender)
	print()
	print()
	new_encrypted, sender, receiver, key = interceptor(encrypted, sender, receiver)
	print()
	print()
	sender, new_decrypted = receive_email(key, sender, receiver, new_encrypted)


# x = "The password 'opntf-rtyjbhRD1IUKJDSR9372pQcLK_MuiYH' has been issued to the team for access. Surveillance conducted at 25 Hilltop Lane indicates a potential compromise of data connected to BLACK ONYX during operations scheduled for Friday 19:30."
x = "Gur cnffjbeq 'bcags-eglwouEQ1VHXWQFE9372cDpYX_ZhvLU' unf orra vffhrq gb gur grnz sbe npprff. Fheirvyynapr pbaqhpgrq ng 25 Uvyygbc Ynar vaqvpngrf n cbgragvny pbzcebzvfr bs qngn pbaarpgrq gb OYNPX BALK qhevat bcrengvbaf fpurqhyrq sbe Sevqnl 19:30."
y = "ishaak@gmail.com"
z = "salim@gmail.com"
intercepted_message(x, y, z)
# interceptor(x, y, z)




