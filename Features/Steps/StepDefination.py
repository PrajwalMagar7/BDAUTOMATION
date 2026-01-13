from behave import *
from selenium.webdriver import Firefox
# from behave.api.pending.step import StepNotImplementedError

@given(u'User is on Registration Page')
def step_imp(context):
    # context.driver=Firefox()
    context.driver.get('https://www.facebook.com/r.php')
    context.driver.maximize_window()

@when(u'User enters firstname')
def step_imp(context):
   context.driver.find_element('name','firstname').send_keys('Ram')   

@when(u'User enters lastname')
def step_imp(context):
    context.driver.find_element('name','lastname').send_keys('Cena')  

@when(u'User enters month')
def step_imp(context):
    context.driver.find_element('name','birthday_month').send_keys('Nov')

@when(u'User enters day')
def step_imp(context):   
    context.driver.find_element('name','birthday_day').send_keys('15')

@when(u'User enters year')
def step_imp(context):
    context.driver.find_element('name','birthday_year').send_keys('2000')

@when(u'User click gender')
def step_imp(context):
    context.driver.find_element('xpath',"//input[@value='2']").click()

@when(u'User enters email')
def step_imp(context):
     context.driver.find_element('xpath',"//input[@aria-label='Mobile number or email']").send_keys('ramcena@gmail.com')

@when(u'User enters password')
def step_imp(context):
    context.driver.find_element('xpath',"//input[@type='password']").send_keys('1234567')

@when(u'User click on Signup button')
def step_imp(context):
     context.driver.find_element('xpath',"//button[@type='submit']").click()         



from behave.api.pending_step import StepNotImplementedError
@then(u'User should be registrated successfully')
def step_impl(context):
    raise StepNotImplementedError(u'Then User should be registrated successfully')


@when(u'User enters  password')
def step_impl(context):
    raise StepNotImplementedError(u'When User enters  password')