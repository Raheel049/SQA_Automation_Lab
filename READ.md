# Selenium basic concepts

`Installition of selenium for Automation testing`
1) To setup python install python latest version installer from python website. Then install on system 
2) install selenium then import selenium webdriver initalize the webdriver.Chrome()
3) now user the initilize veriable to open website by using `veriableName.get("Url")`


# Chrome methods 
1) .get("url") for open the website
2) .back() move back one step
3) .forward() move forwad one step 
4) .refresh() for resfresh tab
5) .current_url() show current url where u are stand
6) .title() show the title of website
7) .quit() it will close the window
8) .maximaze_window()  full screen
7) .minimize_window() half screen

# Locating web elements 
There are many ways to locate element.
1) By.ID                    driver.find_element(By.ID, "login")
2) By.NAME                  driver.find_element(By.NAME, "email")
3) By.ClASS_NAME            driver.find_element(By.CLASS_NAME, "btn")
4) By.TAG_NAME              driver.find_elements(By.TAG_NAME, "a")
5) By.LINK_TEXT             driver.find_element(By.LINK_TEXT, "Sign Up")
6) By.PARTIAL_LINK_Text     driver.find_element(By.PARTIAL_LINK_TEXT, "Sign")
7) By.XPATH                 drive.find_element(By.XPATH, "//input[@id="email"])

# Interacting with forms
In the interacting with forms we will learn how type in text field. 
How to clear the text in the field.
How to click the button.
How to select the dropdown.

.send_keys("Raheel") type text in text field.
.clear() remove the text in the text field.
.click() will be clicked the button

`For the select dropdown we shouuld to import select like wise by selenium.webdriver.support.ui import Select `

now we have methods to select dropdown 
select element the we have three different ways to select 

1) select_by_visible_text()
2) select_by_index("1")
3) select_by_value("1") 


 