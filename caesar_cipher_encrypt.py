# 11. create a program that encrypts a message using a caesar cipher

# your cipher vocabulary should include the following

# - upper case alphabets
# - lower case alphabets
# - numbers
# - special characters and spaces -> ~;:,.?!@#$%^&*()[]{}-=+\/|_<>'"`

# EXAMPLE

# Input:
# ------
# message: hello
# shift: 3


# Expected Output:
# ----------------
# khoor

def shift_in_range(index, shift, max_shift):

	position = index

	if shift >= 0:

		while position >= max_shift:

			position -= max_shift

	else:

		while position < 0:

			position += max_shift

	return position

def encrypt(message, shift):
	
	vocabulary = "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789~!@#$%^&*()_+-=}{[]|;:'<>,./\\? "	
	max_shift = len(vocabulary)
	encrypted = ""

	for char in message:
		
		for i in range(max_shift):
			
			if char == vocabulary[i]:
			
				index = i + shift
				position = shift_in_range(index, shift, max_shift)
				encrypted += vocabulary[position]
				break

	return encrypted







