'''
Program: textfielddemo.py
Chapter 9 example (page 237)
08/14/25

***NOTE: the python module breezypythongui.py MUST be in the same directory as this file for the app to run properly!

App that accepts user input and converts the text to UPPERCASE then displays that as output in chapter 9
'''

from breezypythongui import EasyFrame
from tkinter.font import Font
# Other imports can go here

# Class Header (class name will change project to project)
class TextFieldDemo(EasyFrame):

	# Definition of our classes' constructor method
	def __init__(self):
		"""Sets up the window and the widgets."""
		# Call to the EasyFrame class constructor
		EasyFrame.__init__(self, title = "Text Field Demo", width = 240, height = 160, background = "#00CED1", resizable = False)
		# Add widgets to that EasyFrame window
		self.addLabel("Text Converter", row = 0, column = 0, columnspan = 2, sticky = "news", background = "#1C86EE", font = Font(family = "Comic Sans MS", size = 14))
		self.addLabel(text = "Input", row = 1, column = 0, background = "pink")
		self.inputField = self.addTextField(text = "", row = 1, column = 1)
		self.inputField.focus_set()
		self.inputField.bind("<Return>", lambda event: self.convert())

		# Label and the field for the output
		self.addLabel(text ="output", row = 2, column = 0, background = "pink")
		self.outputField = self.addTextField(text = "", row = 2, column = 1, state = "readonly")

		# The command button
		self.button = self.addButton(text = "Convert", row = 3, column = 0, columnspan = 2, command = self.convert)
		self.button["background"] = "#EE1289" 

	# Definition of the event handler for the button 
	def convert(self):
		''' Grabs the string fron the input field, converts it to upppercase and the outputs the resul.'''
		text = self.inputField.getText()
		result = text.upper()
		self.outputField.setText(result)
		self.inputField.setText("")

		
# End of class block

# Global definition of the main() function
def main():
	# Instantiate an object form the class into mainloop()
	TextFieldDemo().mainloop()

# Global call to main() for program entry
if __name__ == '__main__':
	main()

	
