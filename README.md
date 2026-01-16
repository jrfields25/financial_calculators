# MR. FIELDS'S FINANCIAL CALCULATORS
#### Video Demo:  <(https://youtu.be/KfDMsaPQ8OI)>
#### Description:
My project is, basically, a suite of financial investment calculators. I've used Flask here even though it was completely unnecessary to do so. I just wanted to build a Flask app. I'll soon have a pyscript version of these calculators on my website.

#### Project Components:
I used Flask to create my project. Here are the components of my project:

1. requirements.txt (only requirement is Flask)
2. app.py (Python file that contains the various financial formulae)
3. templates folder (contains items 4 - 10)
4. index.html (home page with links to each financial calculator)
5. simple.html (simple interest calculator page that contains a form for user input and a rendered template for output)
6. compound.html (compound interest calculator page that contains a form for user input and a rendered template for output)
7. continuous.html (continuously compounded interest calculator page that contains a form for user input and a rendered template for output)
8. future.html (future value of a periodic investment calculator page that contains a form for user input and a rendered template for output)
9. present.html (present periodic investment to reach a future amount calculator page that contains a form for user input and a rendered template for output)
10. layout.html (contains the general layout for all pages including the navigation bar)
11. static folder (contains items 12 - 13)
12. chart.jpg (clip art to dress up the home page)
13. styles.css (basic web-page styling)

#### How it Works:
Each of the calculator .html pages contains a form to get input from users. For example, the compound.html page will calculate compound interest and has fields asking for the principal amount in dollars, the interest rate as a percent the number of times the investment is compounded per year, and the number of years the money will be invested. After the inputs are received and the user clicks the "calculate" button (i.e. method == "POST"), the app.py file is called and, in this case, the "compound" function contained in the app.py file is used to calculate the compound interest future amount and interest accrued, with both values being rounded to the nearest cent. Those values are returned and the compound.html page is rendered with those values. If values have not been entered for the variables mentioned (i.e. method == "GET"), the page will appear without any finincial calculations and have blank fields asking users for input.

Inputs in the fields are required. User will get a warning message if they fail to input any of the required information. Further, interest rate can only be a number from 0 - 100 in 0.01 increments and the number of times compounded, where applicable, cannot exceed 365. Using the navigation bar, users can navigate to any other page from any page. Each of the calculators has been tested for accuracy and all are accurate to the nearest cent. Users need not refresh a page to do a second calculation. They can simply re-enter different values and click calculate