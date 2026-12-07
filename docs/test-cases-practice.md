ID	    Title	                        Precondition	 Steps	                Expected	            Priority
TC01	Login with valid credentials	User exists     Enter valid email and password, click Login	Redirected to dashboard	High
TC02	Login with wrong password	User exists	Enter valid email, wrong password	Error message shown, no login	        High
TC03	Login with empty fields	None	Click Login with nothing entered	Validation messages shown	                Medium
TC04    Login with invalid username     User exists      click login with invalid username     Validation messages      High
TC05    Empty password  Medium          User exists       Click login with the username and empty passwords          Password required appears      Medium.

ID	Req	Title	Steps	Expected	Type	Priority
TC-LOGIN-01	REQ-01	Valid login	Enter standard_user / secret_sauce, click Login	Lands on inventory page	Positive, Smoke	High
TC-LOGIN-02	REQ-02	Locked-out user	Enter locked_out_user / secret_sauce	Error: user has been locked out	Negative, EP	High
TC-LOGIN-03	REQ-01	Wrong password	Valid username, wrong password	Error: username and password do not match	Negative, EP	High
TC-LOGIN-04	REQ-01	Empty username	Leave username empty, enter password	Error: username is required	Negative, EP	Medium
TC-LOGIN-05	REQ-01	Empty password	Enter username only	Error: password is required	Negative, EP	Medium
TC-CART-01	REQ-03	Add one item	Log in, add Backpack	Cart badge shows 1	Positive, Smoke	High
TC-CART-02	REQ-03	Remove item from cart	Add item, then remove it	Badge disappears	Positive, Regression	Medium
TC-CHK-01	REQ-04	Full checkout	Add item, checkout with valid details, finish	"Thank you for your order" shown	Positive, Smoke	High
TC-CHK-02	REQ-04	Checkout without postal code	Fill first and last name only	Error: postal code is required	Negative	Medium
TC-CHK-03	REQ-04	Checkout with empty cart	Open checkout with nothing in cart	Expected: blocked or warned (note actual behavior)	Negative, Exploratory	Low