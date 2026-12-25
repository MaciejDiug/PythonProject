from playwright.sync_api import Page, expect

def test_strona(page: Page):
    page.goto("https://example.com")

    expect(page.locator("p").first).to_contain_text("This domain is for use in documentation examples")



from playwright.sync_api import Page, expect

def test_strona2(page: Page):
    page.goto("https://www.qa-practice.com/elements/button/simple")
    page.locator("input[type='submit']").click()

    expect(page.locator("p")).to_contain_text("Submitted")


from playwright.sync_api import Page, expect

def test_strona3(page: Page):
    page.goto("https://www.qa-practice.com/elements/input/simple")

    page.locator("input[type='text']").fill("Adam")
    page.locator("input[type='text']").press("Enter")

    expect(page.locator("#result-text")).to_have_text("Adam")

from playwright.sync_api import Page, expect

def test_strona4(page: Page):
    page.goto("https://qapracticehub.com/")
    page.get_by_text("Forms", exact=True).click()

    page.locator("#login-username").fill("tester")
    page.locator("#login-password").fill("password123")
    page.locator("#login-submit").click()

    expect(page.locator("body")).to_contain_text("Login successful!")



from playwright.sync_api import Page, expect

def test_strona5(page: Page):
    page.goto("https://qapracticehub.com/")
    page.get_by_text("Forms", exact=True).click()
    page.locator("#login-username").fill("tester")
    page.locator("#login-password").fill("zlehaslo123")

    page.locator("#login-submit").click()

    expect(page.locator("body")).to_contain_text("Invalid credentials. Try username: tester, password: password123")

from playwright.sync_api import Page, expect

def test_strona6(page: Page):
    page.goto("https://qapracticehub.com/")
    page.get_by_text("Forms", exact=True).click()
    page.locator("#login-username").fill("tester")
    page.locator("#login-password").fill("")
    page.locator("#login-submit").click()
    expect(page.locator("#login-password")).to_be_visible()
    expect(page.locator("#login-password")).to_have_attribute("required")

from playwright.sync_api import Page, expect

def test_strona7(page: Page):
    page.goto("https://qapracticehub.com/")
    page.get_by_text("Forms", exact=True).click()
    expect(page.locator("#login-password")).to_have_attribute("type", "password")


from playwright.sync_api import Page, expect

def test_strona8(page: Page):
    page.goto("https://qapracticehub.com/")
    page.get_by_text("Forms", exact=True).click()
    expect(page.locator("#login-username")).to_have_attribute("type", "text")



from playwright.sync_api import Page, expect

def test_strona9(page: Page):
    page.goto("https://qapracticehub.com/")
    page.get_by_text("Forms", exact=True).click()
    expect(page.locator("#login-submit")).to_be_visible()


from playwright.sync_api import Page, expect

def test_strona10(page: Page):
    page.goto("https://qapracticehub.com/")
    page.get_by_text("Forms", exact=True).click()
    expect(page.locator("#login-submit")).to_be_enabled()


from playwright.sync_api import Page, expect

def test_strona11(page: Page):
    page.goto("https://qapracticehub.com/")
    page.get_by_text("Forms", exact=True).click()
    expect(page.locator("#register-submit")).to_be_enabled()


from playwright.sync_api import Page, expect

def test_strona12(page: Page):
    page.goto("https://qapracticehub.com/")
    page.get_by_text("Forms", exact=True).click()
    expect(page.locator("#login-submit")).to_have_count(1)


from playwright.sync_api import Page, expect

def test_strona13(page: Page):
    page.goto("https://qapracticehub.com/")
    page.get_by_text("Forms", exact=True).click()
    expect(page.locator("#login-submit")).to_have_text("Login")



from playwright.sync_api import Page, expect

def test_strona14(page: Page):
    page.goto("https://qapracticehub.com/")
    page.get_by_text("Forms", exact=True).click()
    expect(page.locator("#register-submit")).to_have_text("Register")


from playwright.sync_api import Page, expect

def test_strona15(page: Page):
    page.goto("https://qapracticehub.com/")
    page.get_by_text("Forms", exact=True).click()
    page.locator("#login-username").fill("tester")
    expect(page.locator("#login-username")).to_have_value("tester")


from playwright.sync_api import Page, expect

def test_strona16(page: Page):
    page.goto("https://qapracticehub.com/")
    page.get_by_text("Forms", exact=True).click()
    page.locator("#login-password").fill("password123")
    expect(page.locator("#login-password")).to_have_value("password123")



from playwright.sync_api import Page, expect

def test_strona17(page: Page):
    page.goto("https://qapracticehub.com/")
    page.get_by_text("Forms", exact=True).click()
    page.locator("#login-username").fill("tester")
    page.locator("#login-username").clear()
    expect(page.locator("#login-username")).to_have_value("")


from playwright.sync_api import Page, expect

def test_strona18(page: Page):
    page.goto("https://qapracticehub.com/")
    page.get_by_text("Forms", exact=True).click()
    page.locator("#login-username").fill("tester")
    page.locator("#login-username").clear()
    page.locator("#login-username").fill("adam123")
    expect(page.locator("#login-username")).to_have_value("adam123")




from playwright.sync_api import Page, expect

def test_strona19(page: Page):
    page.goto("https://qapracticehub.com/")
    page.get_by_text("Forms", exact=True).click()
    page.locator("#login-username").fill("tester")
    page.locator("#login-username").clear()
    page.locator("#login-username").fill("adam123")
    page.locator("#login-username").press("Control+A")
    page.locator("#login-username").press("Backspace")
    expect(page.locator("#login-username")).to_have_value("")



from playwright.sync_api import Page, expect

def test_strona20(page: Page):
    page.goto("https://qapracticehub.com/")
    page.get_by_text("Forms", exact=True).click()
    page.locator("#login-username").fill("tester")
    page.locator("#login-password").fill("password123")
    page.locator("#login-password").press("Enter")
    expect(page.locator("body")).to_contain_text("Login successful!")



from playwright.sync_api import Page, expect

def test_strona21(page: Page):
    page.goto("https://qapracticehub.com/")
    page.get_by_text("Forms", exact=True).click()
    page.locator("#login-username").fill("tester")
    page.locator("#login-password").fill("zlehaslo123")
    page.locator("#login-password").press("Enter")
    expect(page.locator("body")).to_contain_text("Invalid credentials. Try username: tester, password: password123")



from playwright.sync_api import Page, expect

def test_strona22(page: Page):
    page.goto("https://qapracticehub.com/")
    page.get_by_text("Forms", exact=True).click()
    expect(page.locator("#login-username")).to_be_editable()



from playwright.sync_api import Page, expect

def test_strona23(page: Page):
    page.goto("https://qapracticehub.com/")
    page.get_by_text("Forms", exact=True).click()
    expect(page.locator("#login-submit")).to_be_visible()
    expect(page.locator("#login-submit")).to_be_enabled()


from playwright.sync_api import Page, expect

def test_strona24(page: Page):
    page.goto("https://qapracticehub.com/")
    expect(page.locator("#login-submit")).to_be_hidden()



from playwright.sync_api import Page, expect

def test_strona25(page: Page):
    page.goto("https://qapracticehub.com/")
    page.get_by_text("Forms", exact=True).click()
    expect(page.locator("#login-submit")).to_be_visible()



from playwright.sync_api import Page, expect

def test_strona26(page: Page):
    page.goto("https://qapracticehub.com/")
    page.get_by_text("Forms", exact=True).click()
    expect(page.locator("#login-username")).to_have_value("")



from playwright.sync_api import Page, expect

def test_strona27(page: Page):
    page.goto("https://qapracticehub.com/")
    page.get_by_text("Forms", exact=True).click()
    expect(page.locator("#login-password")).to_have_value("")



from playwright.sync_api import Page, expect

def test_strona28(page: Page):
    page.goto("https://qapracticehub.com/")
    page.get_by_text("Forms", exact=True).click()
    page.locator("#login-username").fill("tester")
    expect(page.locator("#login-username")).to_have_value("tester")



from playwright.sync_api import Page, expect

def test_strona29(page: Page):
    page.goto("https://qapracticehub.com/")
    page.get_by_text("Forms", exact=True).click()
    page.locator("#login-username").fill("tester")
    page.locator("#login-password").fill("password123")
    expect(page.locator("#login-username")).to_have_value("tester")
    expect(page.locator("#login-password")).to_have_value("password123")




from playwright.sync_api import Page, expect

def test_strona30(page: Page):
    page.goto("https://qapracticehub.com/")
    page.get_by_text("Forms", exact=True).click()
    page.locator("#login-username").fill("tester")
    page.locator("#login-username").clear()
    expect(page.locator("#login-username")).to_have_value("")



from playwright.sync_api import Page, expect

def test_strona31(page: Page):
    page.goto("https://qapracticehub.com/")
    page.get_by_text("Forms", exact=True).click()
    page.locator("#login-password").fill("password123")
    page.locator("#login-password").clear()
    expect(page.locator("#login-password")).to_have_value("")




from playwright.sync_api import Page, expect

def test_strona32(page: Page):
    page.goto("https://qapracticehub.com/")
    page.get_by_text("Forms", exact=True).click()
    page.locator("#login-username").fill("tester")
    page.locator("#login-password").fill("password123")
    page.locator("#login-password").clear()
    expect(page.locator("#login-username")).to_have_value("tester")
    expect(page.locator("#login-password")).to_have_value("")



from playwright.sync_api import Page, expect

def test_strona33(page: Page):
    page.goto("https://qapracticehub.com/")
    page.get_by_text("Forms", exact=True).click()
    page.locator("#login-username").fill("tester")
    page.locator("#login-password").fill("password123")
    page.locator("#login-username").fill("tester")
    page.locator("#login-username").clear()
    expect(page.locator("#login-username")).to_have_value("")
    expect(page.locator("#login-password")).to_have_value("password123")



from playwright.sync_api import Page, expect

def test_strona34(page: Page):
    page.goto("https://qapracticehub.com/")
    page.get_by_text("Forms", exact=True).click()
    page.locator("#login-username").fill("tester")
    page.locator("#login-username").press("Control+A")
    page.locator("#login-username").press("Backspace")
    expect(page.locator("#login-username")).to_have_value("")



from playwright.sync_api import Page, expect

def test_strona35(page: Page):
    page.goto("https://qapracticehub.com/")
    page.get_by_text("Forms", exact=True).click()
    page.locator("#login-password").fill("password123")
    page.locator("#login-password").press("Control+A")
    page.locator("#login-password").press("Backspace")
    expect(page.locator("#login-password")).to_have_value("")



from playwright.sync_api import Page, expect
def test_strona36(page: Page):
    page.goto("https://qapracticehub.com/")
    page.get_by_text("Forms", exact=True).click()
    page.locator("#login-username").fill("tester")
    page.locator("#login-password").fill("password123")
    page.locator("#login-username").press("Control+A")
    page.locator("#login-username").press("Backspace")
    expect(page.locator("#login-username")).to_have_value("")
    expect(page.locator("#login-password")).to_have_value("password123")



from playwright.sync_api import Page, expect
def test_strona37(page: Page):
    page.goto("https://qapracticehub.com/")
    page.get_by_text("Forms", exact=True).click()
    page.locator("#login-username").fill("tester")
    page.locator("#login-password").fill("password123")
    expect(page.locator("#login-submit")).to_be_enabled()


from playwright.sync_api import Page, expect
def test_strona38(page: Page):
    page.goto("https://qapracticehub.com/")
    page.get_by_text("Forms", exact=True).click()
    expect(page.locator("#login-submit")).to_be_enabled()


from playwright.sync_api import Page, expect
def test_strona39(page: Page):
    page.goto("https://qapracticehub.com/")
    page.get_by_text("Forms", exact=True).click()
    page.locator("#login-username").fill("tester")
    expect(page.locator("#login-submit")).to_be_enabled()



from playwright.sync_api import Page, expect
def test_strona40(page: Page):
    page.goto("https://qapracticehub.com/")
    page.get_by_text("Forms", exact=True).click()
    page.locator("#login-password").fill("password123")
    expect(page.locator("#login-submit")).to_be_enabled()



from playwright.sync_api import Page, expect
def test_strona41(page: Page):
    page.goto("https://qapracticehub.com/")
    page.get_by_text("Forms", exact=True).click()
    page.locator("#login-username").fill("adam123")
    page.locator("#login-password").fill("xyz")
    expect(page.locator("#login-submit")).to_be_visible()



from playwright.sync_api import Page, expect
def test_strona42(page: Page):
    page.goto("https://qapracticehub.com/")
    page.get_by_text("Forms", exact=True).click()
    page.locator("#login-username").fill("adam123")
    page.locator("#login-password").fill("xyz")
    expect(page.locator("#login-submit")).to_be_enabled()


from playwright.sync_api import Page, expect
def test_strona43(page: Page):
    page.goto("https://qapracticehub.com/")
    page.get_by_text("Forms", exact=True).click()
    page.locator("#login-username").fill("tester")
    page.locator("#login-password").fill("password123")
    expect(page.locator("#login-submit")).to_be_visible()


from playwright.sync_api import Page, expect
def test_strona44(page: Page):
    page.goto("https://qapracticehub.com/")
    page.get_by_text("Forms", exact=True).click()
    expect(page.locator("#login-submit")).to_have_count(1)


from playwright.sync_api import Page, expect
def test_strona45(page: Page):
    page.goto("https://qapracticehub.com/")
    page.get_by_text("Forms", exact=True).click()
    expect(page.locator("#register-submit")).to_have_count(1)


from playwright.sync_api import Page, expect
def test_strona46(page: Page):
    page.goto("https://qapracticehub.com/")
    page.get_by_text("Forms", exact=True).click()
    expect(page.locator("#login-submit")).to_have_text("Login")


from playwright.sync_api import Page, expect
def test_strona47(page: Page):
    page.goto("https://qapracticehub.com/")
    page.get_by_text("Forms", exact=True).click()
    expect(page.locator("#register-submit")).to_have_text("Register")


from playwright.sync_api import Page, expect
def test_strona48(page: Page):
    page.goto("https://qapracticehub.com/")
    page.get_by_text("Forms", exact=True).click()
    expect(page.locator("#login-username")).to_have_attribute("type", "text")


from playwright.sync_api import Page, expect
def test_strona49(page: Page):
    page.goto("https://qapracticehub.com/")
    page.get_by_text("Forms", exact=True).click()
    expect(page.locator("#login-password")).to_have_attribute("type", "password")


from playwright.sync_api import Page, expect
def test_strona50(page: Page):
    page.goto("https://qapracticehub.com/")
    page.get_by_text("Forms", exact=True).click()
    expect(page.locator("#login-username")).to_have_attribute("required", "")


from playwright.sync_api import Page, expect
def test_strona51(page: Page):
    page.goto("https://qapracticehub.com/")
    page.get_by_text("Forms", exact=True).click()
    expect(page.locator("#login-password")).to_have_attribute("required", "")


from playwright.sync_api import Page, expect
def test_strona52(page: Page):
    page.goto("https://qapracticehub.com/")
    page.get_by_text("Forms", exact=True).click()
    expect(page.locator("#login-submit")).to_have_attribute("type", "submit")


from playwright.sync_api import Page, expect
def test_strona53(page: Page):
    page.goto("https://qapracticehub.com/")
    page.get_by_text("Forms", exact=True).click()
    expect(page.locator("#register-submit")).to_have_attribute("type", "submit")



from playwright.sync_api import Page, expect
def test_strona55(page: Page):
    page.goto("https://qapracticehub.com/")
    page.get_by_text("Forms", exact=True).click()
    assert page.locator("#login-password").get_attribute("placeholder") is None



from playwright.sync_api import Page, expect
def test_strona56(page: Page):
    page.goto("https://qapracticehub.com/")
    page.get_by_text("Forms", exact=True).click()
    expect(page.locator("#login-username")).to_have_attribute("name", "username")


from playwright.sync_api import Page, expect
def test_strona57(page: Page):
    page.goto("https://qapracticehub.com/")
    page.get_by_text("Forms", exact=True).click()
    expect(page.locator("#login-password")).to_have_attribute("name", "password")



from playwright.sync_api import Page, expect
def test_strona58(page: Page):
    page.goto("https://qapracticehub.com/")
    page.get_by_text("Forms", exact=True).click()
    expect(page.locator("#login-submit")).to_have_attribute("type", "submit")


from playwright.sync_api import Page, expect
def test_strona59(page: Page):
    page.goto("https://qapracticehub.com/")
    page.get_by_text("Forms", exact=True).click()
    expect(page.locator("#register-submit")).to_have_attribute("type", "submit")


from playwright.sync_api import Page, expect
def test_strona60(page: Page):
    page.goto("https://qapracticehub.com/")
    page.get_by_text("Forms", exact=True).click()
    expect(page.locator("#login-username")).to_have_attribute("id", "login-username")


from playwright.sync_api import Page, expect
def test_strona61(page: Page):
    page.goto("https://qapracticehub.com/")
    page.get_by_text("Forms", exact=True).click()
    expect(page.locator("#login-password")).to_have_attribute("id", "login-password")


from playwright.sync_api import Page, expect
def test_strona62(page: Page):
    page.goto("https://qapracticehub.com/")
    page.get_by_text("Forms", exact=True).click()
    expect(page.locator("#login-submit")).to_have_attribute("id", "login-submit")



from playwright.sync_api import Page, expect
def test_strona63(page: Page):
    page.goto("https://qapracticehub.com/")
    page.get_by_text("Forms", exact=True).click()
    expect(page.locator("#register-submit")).to_have_attribute("id", "register-submit")


from playwright.sync_api import Page, expect
def test_strona64(page: Page):
    page.goto("https://qapracticehub.com/")
    page.get_by_text("Forms", exact=True).click()
    assert page.locator("#login-username").get_attribute("autocomplete") is None


from playwright.sync_api import Page, expect
def test_strona65(page: Page):
    page.goto("https://qapracticehub.com/")
    page.get_by_text("Forms", exact=True).click()
    assert page.locator("#login-password").get_attribute("autocomplete") is None


from playwright.sync_api import Page, expect
def test_strona66(page: Page):
    page.goto("https://qapracticehub.com/")
    page.get_by_text("Forms", exact=True).click()
    assert page.locator("#login-submit").get_attribute("disabled") is None



from playwright.sync_api import Page, expect
def test_strona67(page: Page):
    page.goto("https://qapracticehub.com/")
    page.get_by_text("Forms", exact=True).click()
    assert page.locator("#register-submit").get_attribute("disabled") is None



from playwright.sync_api import Page, expect
def test_strona68(page: Page):
    page.goto("https://qapracticehub.com/")
    page.get_by_text("Forms", exact=True).click()
    assert page.locator("#login-username").get_attribute("readonly") is None


from playwright.sync_api import Page, expect
def test_strona69(page: Page):
    page.goto("https://qapracticehub.com/")
    page.get_by_text("Forms", exact=True).click()
    assert page.locator("#login-password").get_attribute("readonly") is None


from playwright.sync_api import Page, expect
def test_strona70(page: Page):
    page.goto("https://qapracticehub.com/")
    page.get_by_text("Forms", exact=True).click()
    assert page.locator("#login-username").get_attribute("maxlength") is None


from playwright.sync_api import Page, expect
def test_strona71(page: Page):
    page.goto("https://qapracticehub.com/")
    page.get_by_text("Forms", exact=True).click()
    assert page.locator("#login-password").get_attribute("maxlength") is None


from playwright.sync_api import Page, expect
def test_strona72(page: Page):
    page.goto("https://qapracticehub.com/")
    page.get_by_text("Forms", exact=True).click()
    expect(page.locator("#login-username")).to_have_attribute("data-testid", "login-username")



from playwright.sync_api import Page, expect
def test_strona73(page: Page):
    page.goto("https://qapracticehub.com/")
    page.get_by_text("Forms", exact=True).click()
    expect(page.locator("#login-password")).to_have_attribute("data-testid", "login-password")


from playwright.sync_api import Page, expect
def test_strona74(page: Page):
    page.goto("https://qapracticehub.com/")
    page.get_by_text("Forms", exact=True).click()
    expect(page.locator("#login-submit")).to_have_attribute("data-testid", "login-submit")



from playwright.sync_api import Page, expect
def test_strona75(page: Page):
    page.goto("https://qapracticehub.com/")
    page.get_by_text("Forms", exact=True).click()
    expect(page.locator("#register-submit")).to_have_attribute("data-testid", "register-submit")


from playwright.sync_api import Page, expect
def test_strona76(page: Page):
    page.goto("https://qapracticehub.com/")
    page.get_by_text("Forms", exact=True).click()
    expect(page.locator("#login-username")).to_have_count(1)



from playwright.sync_api import Page, expect
def test_strona77(page: Page):
    page.goto("https://qapracticehub.com/")
    page.get_by_text("Forms", exact=True).click()
    expect(page.locator("#login-password")).to_have_count(1)


from playwright.sync_api import Page, expect
def test_strona78(page: Page):
    page.goto("https://qapracticehub.com/")
    page.get_by_text("Forms", exact=True).click()
    expect(page.locator("#login-submit")).to_have_count(1)


from playwright.sync_api import Page, expect
def test_strona79(page: Page):
    page.goto("https://qapracticehub.com/")
    page.get_by_text("Forms", exact=True).click()
    expect(page.locator("#register-submit")).to_have_count(1)

from playwright.sync_api import Page, expect
def test_strona80(page: Page):
    page.goto("https://qapracticehub.com/")
    page.get_by_text("Forms", exact=True).click()
    expect(page.locator("input")).to_have_count(62)


from playwright.sync_api import Page, expect
def test_strona81(page: Page):
    page.goto("https://qapracticehub.com/")
    page.get_by_text("Forms", exact=True).click()
    assert page.locator("input").count() == 62


from playwright.sync_api import Page, expect
def test_strona82(page: Page):
    page.goto("https://qapracticehub.com/")
    page.get_by_text("Forms", exact=True).click()
    assert page.locator("input").count() > 50


from playwright.sync_api import Page, expect
def test_strona83(page: Page):
    page.goto("https://qapracticehub.com/")
    page.get_by_text("Forms", exact=True).click()
    assert page.locator("input").count() < 100


from playwright.sync_api import Page, expect
def test_strona84(page: Page):
    page.goto("https://qapracticehub.com/")
    page.get_by_text("Forms", exact=True).click()
    assert page.locator("input").count() >= 60



from playwright.sync_api import Page, expect
def test_strona85(page: Page):
    page.goto("https://qapracticehub.com/")
    page.get_by_text("Forms", exact=True).click()
    assert page.locator("input").count() <= 70


from playwright.sync_api import Page, expect
def test_strona86(page: Page):
    page.goto("https://qapracticehub.com/")
    page.get_by_text("Forms", exact=True).click()
    assert page.locator("input").count() == 62 or page.locator("input").count() == 63


from playwright.sync_api import Page, expect
def test_strona87(page: Page):
    page.goto("https://qapracticehub.com/")
    page.get_by_text("Forms", exact=True).click()
    assert page.locator("input").count() == 62 and page.locator("input").count() > 50


from playwright.sync_api import Page, expect
def test_strona88(page: Page):
    page.goto("https://qapracticehub.com/")
    page.get_by_text("Forms", exact=True).click()
    assert page.locator("input").count() != 0



from playwright.sync_api import Page, expect
def test_strona89(page: Page):
    page.goto("https://qapracticehub.com/")
    page.get_by_text("Forms", exact=True).click()
    assert page.locator("input").count() != 62 or page.locator("input").count() == 62



from playwright.sync_api import Page, expect
def test_strona90(page: Page):
    page.goto("https://qapracticehub.com/")
    page.get_by_text("Forms", exact=True).click()
    assert page.locator("input").count() > 0 and page.locator("input").count() < 100



from playwright.sync_api import Page, expect
def test_strona91(page: Page):
    page.goto("https://qapracticehub.com/")
    page.get_by_text("Forms", exact=True).click()
    page.locator("#login-username").fill("tester")
    page.locator("#login-password").fill("password123")
    page.locator("#login-submit").click()
    expect(page.locator("body")).to_contain_text("Login successful")


from playwright.sync_api import Page, expect
def test_strona92(page: Page):
    page.goto("https://qapracticehub.com/")
    page.get_by_text("Forms", exact=True).click()
    page.locator("#login-username").fill("tester")
    page.locator("#login-password").fill("zlehaslo123")
    page.locator("#login-submit").click()
    expect(page.locator("body")).to_contain_text("Invalid credentials")



from playwright.sync_api import Page, expect
def test_strona93(page: Page):
    page.goto("https://qapracticehub.com/")
    page.get_by_text("Forms", exact=True).click()
    page.locator("#login-username").fill("adam123")
    page.locator("#login-password").fill("password123")
    page.locator("#login-submit").click()
    expect(page.locator("body")).to_contain_text("Invalid credentials")



from playwright.sync_api import Page, expect

def test_strona94(page: Page):
    page.goto("https://qapracticehub.com/")
    page.get_by_text("Forms", exact=True).click()

    page.locator("#login-username").clear()
    page.locator("#login-password").clear()

    page.locator("#login-submit").click()

    expect(page.locator("#login-username")).to_have_value("")
    expect(page.locator("#login-password")).to_have_value("")




from playwright.sync_api import Page, expect

def test_strona95(page: Page):
    page.goto("https://qapracticehub.com/")
    page.get_by_text("Forms", exact=True).click()
    page.locator("#login-username").fill("adam12345")
    expect(page.locator("#login-username")).to_have_value("adam12345")


from playwright.sync_api import Page, expect

def test_strona96(page: Page):
    page.goto("https://qapracticehub.com/")
    page.get_by_text("Forms", exact=True).click()
    page.locator("#login-password").fill("password123")
    expect(page.locator("#login-password")).to_have_value("password123")




from playwright.sync_api import Page, expect

def test_strona97(page: Page):
    page.goto("https://qapracticehub.com/")
    page.get_by_text("Forms", exact=True).click()
    page.locator("#login-username").fill("tester")
    page.locator("#login-password").fill("password123")
    expect(page.locator("#login-submit")).to_be_visible()



from playwright.sync_api import Page, expect

def test_strona98(page: Page):
    page.goto("https://qapracticehub.com/")
    page.get_by_text("Forms", exact=True).click()
    page.locator("#login-username").fill("tester")
    page.locator("#login-password").fill("password123")
    expect(page.locator("#login-submit")).to_be_enabled()



from playwright.sync_api import Page, expect

def test_strona99(page: Page):
    page.goto("https://qapracticehub.com/")
    page.get_by_text("Forms", exact=True).click()
    page.locator("#login-username").fill("tester")
    page.locator("#login-password").fill("password123")
    page.locator("#login-username").clear()
    expect(page.locator("#login-username")).to_have_value("")





from playwright.sync_api import Page, expect

def test_strona100(page: Page):
    page.goto("https://qapracticehub.com/")
    page.get_by_text("Forms", exact=True).click()
    page.locator("#login-username").fill("tester")
    page.locator("#login-password").fill("password123")
    page.locator("#login-username").clear()
    expect(page.locator("#login-password")).to_have_value("password123")




from playwright.sync_api import Page, expect

def test_strona101(page: Page):
    page.goto("https://qapracticehub.com/")
    page.get_by_text("Forms", exact=True).click()
    page.locator("#login-username").fill("tester")
    page.locator("#login-password").fill("password123")
    page.locator("#login-password").clear()
    expect(page.locator("#login-password")).to_have_value("")


from playwright.sync_api import Page, expect

def test_strona102(page: Page):
    page.goto("https://qapracticehub.com/")
    page.get_by_text("Forms", exact=True).click()
    page.locator("#login-username").fill("tester")
    page.locator("#login-password").fill("password123")
    page.locator("#login-password").clear()
    expect(page.locator("#login-username")).to_have_value("tester")




from playwright.sync_api import Page, expect

def test_strona103(page: Page):
    page.goto("https://qapracticehub.com/")
    page.get_by_text("Forms", exact=True).click()
    page.locator("#login-username").fill("adam123")
    page.locator("#login-password").fill("haslo456")
    expect(page.locator("#login-username")).to_have_value("adam123")
    expect(page.locator("#login-password")).to_have_value("haslo456")



from playwright.sync_api import Page, expect

def test_strona104(page: Page):
    page.goto("https://qapracticehub.com/")
    page.get_by_text("Forms", exact=True).click()
    expect(page.locator("#login-username")).to_have_attribute("type", "text")
    expect(page.locator("#login-password")).to_have_attribute("type", "password")



from playwright.sync_api import Page, expect

def test_strona105(page: Page):
    page.goto("https://qapracticehub.com/")
    page.get_by_text("Forms", exact=True).click()
    expect(page.locator("#login-username")).to_have_attribute("required", "")
    expect(page.locator("#login-password")).to_have_attribute("required", "")



from playwright.sync_api import Page, expect

def test_strona106(page: Page):
    page.goto("https://qapracticehub.com/")
    page.get_by_text("Forms", exact=True).click()
    expect(page.locator("#login-submit")).to_have_attribute("type", "submit")
    expect(page.locator("#register-submit")).to_have_attribute("type", "submit")


from playwright.sync_api import Page, expect
def test_strona107(page: Page):
    page.goto("https://qapracticehub.com/")
    page.get_by_text("Forms", exact=True).click()
    assert page.locator("button").count() > 0



from playwright.sync_api import Page, expect
def test_strona108(page: Page):
    page.goto("https://qapracticehub.com/")
    page.get_by_text("Forms", exact=True).click()
    assert page.locator("#login-submit").count() == 1


from playwright.sync_api import Page, expect
def test_strona109(page: Page):
    page.goto("https://qapracticehub.com/")
    page.get_by_text("Forms", exact=True).click()
    assert page.locator("#register-submit").count() == 1



from playwright.sync_api import Page, expect
def test_strona110(page: Page):
    page.goto("https://qapracticehub.com/")
    page.get_by_text("Forms", exact=True).click()
    assert page.locator("input[type='password']").count() == 2



from playwright.sync_api import Page, expect
def test_strona111(page: Page):
    page.goto("https://qapracticehub.com/")
    page.get_by_text("Forms", exact=True).click()
    assert page.locator("input[type='text']").count() == 23


from playwright.sync_api import Page, expect
def test_strona112(page: Page):
    page.goto("https://qapracticehub.com/")
    page.get_by_text("Forms", exact=True).click()
    assert page.locator("input[type='email']").count() == 4



from playwright.sync_api import Page, expect
def test_strona113(page: Page):
    page.goto("https://qapracticehub.com/")
    page.get_by_text("Forms", exact=True).click()
    assert page.locator("input[type='number']").count() > 0



from playwright.sync_api import Page, expect
def test_strona114(page: Page):
    page.goto("https://qapracticehub.com/")
    page.get_by_text("Forms", exact=True).click()
    assert page.locator("input[type='checkbox']").count() > 0


from playwright.sync_api import Page, expect

def test_strona115(page: Page):
    page.goto("https://qapracticehub.com/")
    page.get_by_text("Forms", exact=True).click()
    expect(page.locator("input[type='checkbox']").first).not_to_be_checked()



def test_strona116(page: Page):
    page.goto("https://qapracticehub.com/")
    page.get_by_text("Forms", exact=True).click()
    page.locator("#skill-selenium").evaluate("(element) => element.checked = true")
    expect(page.locator("#skill-selenium")).to_be_checked()


def test_strona117(page: Page):
    page.goto("https://qapracticehub.com/")
    page.get_by_text("Forms", exact=True).click()
    page.locator("#skill-selenium").evaluate("(element) => element.checked = false")
    expect(page.locator("#skill-selenium")).not_to_be_checked()


def test_strona118(page: Page):
    page.goto("https://qapracticehub.com/")
    page.get_by_text("Forms", exact=True).click()
    expect(page.locator("#skill-selenium")).not_to_be_checked()


def test_strona119(page: Page):
    page.goto("https://qapracticehub.com/")
    page.get_by_text("Forms", exact=True).click()
    expect(page.locator("input[type='checkbox']").nth(1)).not_to_be_checked()


def test_strona120(page: Page):
    page.goto("https://qapracticehub.com/")
    page.get_by_text("Forms", exact=True).click()

    page.locator("input[type='checkbox']").nth(1).evaluate("(element) => element.checked = true")

    expect(page.locator("input[type='checkbox']").nth(1)).to_be_checked()


def test_strona121(page: Page):
    page.goto("https://qapracticehub.com/")
    page.get_by_text("Forms", exact=True).click()

    expect(page.locator("input[type='checkbox']").nth(2)).not_to_be_checked()


def test_strona122(page: Page):
    page.goto("https://qapracticehub.com/")
    page.get_by_text("Forms", exact=True).click()

    page.locator("input[type='checkbox']").nth(2).evaluate("(element) => element.checked = true")

    expect(page.locator("input[type='checkbox']").nth(2)).to_be_checked()


def test_strona123(page: Page):
    page.goto("https://qapracticehub.com/")
    page.get_by_text("Forms", exact=True).click()
    assert page.locator("input[type='checkbox']").count() == 16



def test_strona124(page: Page):
    page.goto("https://qapracticehub.com/")
    page.get_by_text("Forms", exact=True).click()
    assert page.locator("input[type='checkbox']:checked").count() == 0


def test_strona125(page: Page):
    page.goto("https://qapracticehub.com/")
    page.get_by_text("Forms", exact=True).click()

    page.locator("input[type='checkbox']").nth(0).evaluate("(element) => element.checked = true")
    page.locator("input[type='checkbox']").nth(1).evaluate("(element) => element.checked = true")

    assert page.locator("input[type='checkbox']:checked").count() == 2



def test_strona126(page: Page):
    page.goto("https://qapracticehub.com/")
    page.get_by_text("Forms", exact=True).click()

    page.locator("input[type='checkbox']").nth(0).evaluate("(element) => element.checked = true")
    page.locator("input[type='checkbox']").nth(1).evaluate("(element) => element.checked = true")
    page.locator("input[type='checkbox']").nth(0).evaluate("(element) => element.checked = false")

    assert page.locator("input[type='checkbox']:checked").count() == 1


def test_strona127(page: Page):
    page.goto("https://qapracticehub.com/")
    page.get_by_text("Forms", exact=True).click()

    for checkbox in page.locator("input[type='checkbox']").all():
        checkbox.evaluate("(element) => element.checked = true")

    assert page.locator("input[type='checkbox']:checked").count() == 16




def test_strona128(page: Page):
    page.goto("https://qapracticehub.com/")
    page.get_by_text("Forms", exact=True).click()

    for checkbox in page.locator("input[type='checkbox']").all():
        checkbox.evaluate("(element) => element.checked = true")

    for checkbox in page.locator("input[type='checkbox']").all():
        checkbox.evaluate("(element) => element.checked = false")

    assert page.locator("input[type='checkbox']:checked").count() == 0




def test_strona129(page: Page):
    page.goto("https://qapracticehub.com/")
    page.get_by_text("Forms", exact=True).click()

    page.locator("input[type='checkbox'][value='selenium']").first.evaluate("(element) => element.checked = true")


    assert page.locator("input[type='checkbox'][value='selenium']:checked").count() == 1



def test_strona130(page: Page):
    page.goto("https://qapracticehub.com/")
    page.get_by_text("Forms", exact=True).click()

    for checkbox in page.locator("input[type='checkbox']").all():
        print(checkbox.get_attribute("value"))

    page.locator("input[type='checkbox'][value='selenium']").first.evaluate("(element) => element.checked = true")
    page.locator("input[type='checkbox'][value='playwright']").first.evaluate("(element) => element.checked = true")


    assert page.locator("input[type='checkbox']:checked").count() == 2





def test_strona131(page: Page):
    page.goto("https://qapracticehub.com/")
    page.get_by_text("Forms", exact=True).click()

    assert page.locator("input[type='checkbox'][value='selenium']").first.get_attribute("value") == "selenium"




def test_strona132(page: Page):
    page.goto("https://qapracticehub.com/")
    page.get_by_text("Forms", exact=True).click()
    assert page.locator("input[type='checkbox'][value='selenium']").count() == 2




def test_strona133(page: Page):
    page.goto("https://qapracticehub.com/")
    page.get_by_text("Forms", exact=True).click()
    assert page.locator("input[type='checkbox'][value='playwright']").count() == 2


def test_strona134(page: Page):
    page.goto("https://qapracticehub.com/")
    page.get_by_text("Forms", exact=True).click()
    assert (
            page.locator("input[type='checkbox'][value='selenium']").count()
            + page.locator("input[type='checkbox'][value='playwright']").count()
    ) == 4


def test_strona135(page: Page):
    page.goto("https://qapracticehub.com/")
    page.get_by_text("Forms", exact=True).click()

    assert page.locator(
        "input[type='checkbox'][value='selenium'], input[type='checkbox'][value='playwright']"
    ).count() == 4



def test_strona136(page: Page):
    page.goto("https://qapracticehub.com/")
    page.get_by_text("Forms", exact=True).click()
    assert page.locator("input[type='checkbox'][value='cypress']").count() > 0


def test_strona137(page: Page):
    page.goto("https://qapracticehub.com/")
    page.get_by_text("Forms", exact=True).click()
    assert page.locator("input[type='checkbox'][value='python']").count() == 0


def test_strona138(page: Page):
    page.goto("https://qapracticehub.com/")
    page.get_by_text("Forms", exact=True).click()
    expect(page.locator("input[type='checkbox'][value='selenium']").first).to_be_hidden()


def test_strona139(page: Page):
    page.goto("https://qapracticehub.com/")
    page.get_by_text("Forms", exact=True).click()

    expect(page.locator("#skill-selenium")).to_have_count(1)
    expect(page.locator("#skill-selenium")).to_be_hidden()


def test_strona140(page: Page):
    page.goto("https://qapracticehub.com/")
    page.get_by_text("Forms", exact=True).click()

    expect(page.locator("#framework-selenium")).to_have_count(1)
    expect(page.locator("#framework-selenium")).to_be_hidden()


def test_strona141(page: Page):
    page.goto("https://qapracticehub.com/")
    page.get_by_text("Forms", exact=True).click()

    expect(page.locator("#skill-selenium")).to_have_count(1)
    expect(page.locator("#skill-selenium")).to_be_hidden()

    expect(page.locator("#framework-selenium")).to_have_count(1)
    expect(page.locator("#framework-selenium")).to_be_hidden()


def test_strona142(page: Page):
    page.goto("https://qapracticehub.com/")
    page.get_by_text("Forms", exact=True).click()

    expect(page.locator("#skill-selenium")).not_to_be_checked()


def test_strona143(page: Page):
    page.goto("https://qapracticehub.com/")
    page.get_by_text("Forms", exact=True).click()

    expect(page.locator("#framework-selenium")).not_to_be_checked()


def test_strona144(page: Page):
    page.goto("https://qapracticehub.com/")
    page.get_by_text("Forms", exact=True).click()

    expect(page.locator("#skill-selenium")).to_be_hidden()
    expect(page.locator("#skill-selenium")).not_to_be_checked()


def test_strona145(page: Page):
    page.goto("https://qapracticehub.com/")
    page.get_by_text("Forms", exact=True).click()

    expect(page.locator("#framework-selenium")).to_be_hidden()
    expect(page.locator("#framework-selenium")).not_to_be_checked()


def test_strona146(page: Page):
    page.goto("https://qapracticehub.com/")
    page.get_by_text("Forms", exact=True).click()

    assert page.locator("input[type='checkbox']:checked").count() == 0




def test_strona147(page: Page):
    page.goto("https://qapracticehub.com/")
    page.get_by_text("Forms", exact=True).click()


    for checkbox in page.locator("input[type='checkbox']").all()[:2]:
        checkbox.evaluate("(element) => element.checked = true")

    assert page.locator("input[type='checkbox']:checked").count() == 2



def test_strona148(page: Page):
    page.goto("https://qapracticehub.com/")
    page.get_by_text("Forms", exact=True).click()


    for checkbox in page.locator("input[type='checkbox']").all()[:3]:
        checkbox.evaluate("(element) => element.checked = true")

    assert page.locator("input[type='checkbox']:checked").count() == 3


def test_strona149(page: Page):
    page.goto("https://qapracticehub.com/")
    page.get_by_text("Forms", exact=True).click()

    page.locator("input[type='checkbox']").last.evaluate("(element) => element.checked = true")

    assert page.locator("input[type='checkbox']:checked").count() == 1



def test_strona150(page: Page):
    page.goto("https://qapracticehub.com/")
    page.get_by_text("Forms", exact=True).click()

    page.locator("input[type='checkbox']").nth(-1).evaluate("(element) => element.checked = true")

    assert page.locator("input[type='checkbox']:checked").count() == 1


def test_strona151(page: Page):
    page.goto("https://qapracticehub.com/")
    page.get_by_text("Forms", exact=True).click()

    page.locator("input[type='checkbox']").nth(-2).evaluate("(element) => element.checked = true")


def test_strona152(page: Page):
    page.goto("https://qapracticehub.com/")
    page.get_by_text("Forms", exact=True).click()

    page.locator("input[type='checkbox']").nth(-3).evaluate("(element) => element.checked = true")

    assert page.locator("input[type='checkbox']:checked").count() == 1


def test_strona153(page: Page):
    page.goto("https://qapracticehub.com/")
    page.get_by_text("Forms", exact=True).click()

    page.locator("input[type='checkbox']").last.evaluate("(element) => element.checked = true")
    page.locator("input[type='checkbox']").last.evaluate("(element) => element.checked = false")

    assert page.locator("input[type='checkbox']:checked").count() == 0


def test_strona154(page: Page):
    page.goto("https://qapracticehub.com/")
    page.get_by_text("Forms", exact=True).click()

    page.locator("input[type='checkbox']").nth(-2).evaluate("(element) => element.checked = true")
    page.locator("input[type='checkbox']").nth(-2).evaluate("(element) => element.checked = false")

    assert page.locator("input[type='checkbox']:checked").count() == 0


def test_strona155(page: Page):
    page.goto("https://qapracticehub.com/")
    page.get_by_text("Forms", exact=True).click()

    checkboxes = page.locator("input[type='checkbox']").all()

    for checkbox in checkboxes[-3:]:
        checkbox.evaluate("(element) => element.checked = true")

    assert page.locator("input[type='checkbox']:checked").count() == 3




def test_strona156(page: Page):
    page.goto("https://qapracticehub.com/")
    page.get_by_text("Forms", exact=True).click()

    checkboxes = page.locator("input[type='checkbox']").all()

    for checkbox in checkboxes[-3:]:
        checkbox.evaluate("(element) => element.checked = true")

    assert page.locator("input[type='checkbox']:checked").count() == 3




def test_strona157(page: Page):
    page.goto("https://qapracticehub.com/")
    page.get_by_text("Forms", exact=True).click()

    checkboxes = page.locator("input[type='checkbox']").all()

    for checkbox in checkboxes:
        checkbox.evaluate("(element) => element.checked = true")

    for checkbox in checkboxes[-4:]:
        checkbox.evaluate("(element) => element.checked = false")

    assert page.locator("input[type='checkbox']:checked").count() == 12



def test_strona158(page: Page):
    page.goto("https://qapracticehub.com/")
    page.get_by_text("Forms", exact=True).click()

    checkboxes = page.locator("input[type='checkbox']").all()

    for checkbox in checkboxes:
        checkbox.evaluate("(element) => element.checked = true")

    for checkbox in checkboxes[:4]:
        checkbox.evaluate("(element) => element.checked = false")

    assert page.locator("input[type='checkbox']:checked").count() == 12




def test_strona159(page: Page):
    page.goto("https://qapracticehub.com/")
    page.get_by_text("Forms", exact=True).click()

    checkboxes = page.locator("input[type='checkbox']").all()

    for checkbox in checkboxes:
        checkbox.evaluate("(element) => element.checked = true")

    for checkbox in checkboxes[::2]:
        checkbox.evaluate("(element) => element.checked = false")

    assert page.locator("input[type='checkbox']:checked").count() == 8




def test_strona160(page: Page):
    page.goto("https://qapracticehub.com/")
    page.get_by_text("Forms", exact=True).click()

    checkboxes = page.locator("input[type='checkbox']").all()

    for checkbox in checkboxes:
        checkbox.evaluate("(element) => element.checked = true")

    for checkbox in checkboxes[1::2]:
        checkbox.evaluate("(element) => element.checked = false")

    assert page.locator("input[type='checkbox']:checked").count() == 8




def test_strona161(page: Page):
    page.goto("https://qapracticehub.com/")
    page.get_by_text("Forms", exact=True).click()

    checkboxes = page.locator("input[type='checkbox']").all()

    for checkbox in checkboxes[0::3]:
        checkbox.evaluate("(element) => element.checked = true")

    assert page.locator("input[type='checkbox']:checked").count() == 6



def test_strona162(page: Page):
    page.goto("https://qapracticehub.com/")
    page.get_by_text("Forms", exact=True).click()

    checkboxes = page.locator("input[type='checkbox']").all()

    for checkbox in checkboxes[1::3]:
        checkbox.evaluate("(element) => element.checked = true")

    assert page.locator("input[type='checkbox']:checked").count() == 5



def test_strona163(page: Page):
    page.goto("https://qapracticehub.com/")
    page.get_by_text("Forms", exact=True).click()

    checkboxes = page.locator("input[type='checkbox']").all()

    for checkbox in checkboxes[0::4]:
        checkbox.evaluate("(element) => element.checked = true")

    assert page.locator("input[type='checkbox']:checked").count() == 4


def test_strona164(page: Page):
    page.goto("https://qapracticehub.com/")
    page.get_by_text("Forms", exact=True).click()

    checkboxes = page.locator("input[type='checkbox']").all()

    for checkbox in checkboxes[1::4]:
        checkbox.evaluate("(element) => element.checked = true")

    assert page.locator("input[type='checkbox']:checked").count() == 4



def test_strona165(page: Page):
    page.goto("https://qapracticehub.com/")
    page.get_by_text("Forms", exact=True).click()

    checkboxes = page.locator("input[type='checkbox']").all()

    for checkbox in checkboxes[0::5]:
        checkbox.evaluate("(element) => element.checked = true")

    assert page.locator("input[type='checkbox']:checked").count() == 4



def test_strona166(page: Page):
    page.goto("https://qapracticehub.com/")
    page.get_by_text("Forms", exact=True).click()

    checkboxes = page.locator("input[type='checkbox']").all()

    for checkbox in checkboxes[1::5]:
        checkbox.evaluate("(element) => element.checked = true")

    assert page.locator("input[type='checkbox']:checked").count() == 3




def test_strona167(page: Page):
    page.goto("https://qapracticehub.com/")
    page.get_by_text("Forms", exact=True).click()

    checkboxes = page.locator("input[type='checkbox']").all()

    for i in range(0, 16, 2):
        checkboxes[i].evaluate("(element) => element.checked = true")

    assert page.locator("input[type='checkbox']:checked").count() == 8


def test_strona168(page: Page):
    page.goto("https://qapracticehub.com/")
    page.get_by_text("Forms", exact=True).click()

    checkboxes = page.locator("input[type='checkbox']").all()

    for i in range(1, 16, 2):
        checkboxes[i].evaluate("(element) => element.checked = true")

    assert page.locator("input[type='checkbox']:checked").count() == 8



def test_strona169(page: Page):
    page.goto("https://qapracticehub.com/")
    page.get_by_text("Forms", exact=True).click()

    checkboxes = page.locator("input[type='checkbox']").all()

    for checkbox in checkboxes:
        checkbox.evaluate("(element) => element.checked = true")

    for i in range(0, 16, 2):
        checkboxes[i].evaluate("(element) => element.checked = false")

    assert page.locator("input[type='checkbox']:checked").count() == 8




def test_strona170(page: Page):
    page.goto("https://qapracticehub.com/")
    page.get_by_text("Forms", exact=True).click()

    checkboxes = page.locator("input[type='checkbox']").all()

    for checkbox in checkboxes:
        checkbox.evaluate("(element) => element.checked = true")

    for i in range(1, 16, 2):
        checkboxes[i].evaluate("(element) => element.checked = false")

    assert page.locator("input[type='checkbox']:checked").count() == 8




def test_strona171(page: Page):
    page.goto("https://qapracticehub.com/")
    page.get_by_text("Forms", exact=True).click()

    checkboxes = page.locator("input[type='checkbox']").all()

    for i in range(4, 12):
        checkboxes[i].evaluate("(element) => element.checked = true")

    assert page.locator("input[type='checkbox']:checked").count() == 8




def test_strona172(page: Page):
    page.goto("https://qapracticehub.com/")
    page.get_by_text("Forms", exact=True).click()

    checkboxes = page.locator("input[type='checkbox']").all()

    for checkbox in checkboxes:
        checkbox.evaluate("(element) => element.checked = true")

    for i in range(4, 12):
        checkboxes[i].evaluate("(element) => element.checked = false")

    assert page.locator("input[type='checkbox']:checked").count() == 8





def test_strona173(page: Page):
    page.goto("https://qapracticehub.com/")
    page.get_by_text("Forms", exact=True).click()

    checkboxes = page.locator("input[type='checkbox']").all()

    for i in range(2, 10):
        checkboxes[i].evaluate("(element) => element.checked = true")

    assert page.locator("input[type='checkbox']:checked").count() == 8




def test_strona174(page: Page):
    page.goto("https://qapracticehub.com/")
    page.get_by_text("Forms", exact=True).click()

    checkboxes = page.locator("input[type='checkbox']").all()

    for checkbox in checkboxes:
        checkbox.evaluate("(element) => element.checked = true")

    for i in range(2, 10):
        checkboxes[i].evaluate("(element) => element.checked = false")

    assert page.locator("input[type='checkbox']:checked").count() == 8






def test_strona175(page: Page):
    page.goto("https://qapracticehub.com/")
    page.get_by_text("Forms", exact=True).click()

    checkboxes = page.locator("input[type='checkbox']").all()

    for checkbox in checkboxes:
        checkbox.evaluate("(element) => element.checked = true")

    for i in range(0, 4):
        checkboxes[i].evaluate("(element) => element.checked = false")


    for i in range(12, 16):
        checkboxes[i].evaluate("(element) => element.checked = false")

    assert page.locator("input[type='checkbox']:checked").count() == 8









def test_strona176(page: Page):
    page.goto("https://qapracticehub.com/")
    page.get_by_text("Forms", exact=True).click()

    checkboxes = page.locator("input[type='checkbox']").all()

    for checkbox in checkboxes:
        checkbox.evaluate("(element) => element.checked = true")

    for i in range(0, 3):
        checkboxes[i].evaluate("(element) => element.checked = false")


    for i in range(6, 10):
        checkboxes[i].evaluate("(element) => element.checked = false")


    for i in range(13, 16):
        checkboxes[i].evaluate("(element) => element.checked = false")

    assert page.locator("input[type='checkbox']:checked").count() == 6






def test_strona177(page: Page):
    page.goto("https://qapracticehub.com/")
    page.get_by_text("Forms", exact=True).click()

    checkboxes = page.locator("input[type='checkbox']").all()

    for checkbox in checkboxes:
        checkbox.evaluate("(element) => element.checked = true")

    for i in range(1, 5):
        checkboxes[i].evaluate("(element) => element.checked = false")


    for i in range(8, 12):
        checkboxes[i].evaluate("(element) => element.checked = false")


    assert page.locator("input[type='checkbox']:checked").count() == 8






def test_strona178(page: Page):
    page.goto("https://qapracticehub.com/")
    page.get_by_text("Forms", exact=True).click()

    checkboxes = page.locator("input[type='checkbox']").all()

    for checkbox in checkboxes:
        checkbox.evaluate("(element) => element.checked = true")

    for i in range(0, 5):
        checkboxes[i].evaluate("(element) => element.checked = false")


    for i in range(10, 15):
        checkboxes[i].evaluate("(element) => element.checked = false")


    assert page.locator("input[type='checkbox']:checked").count() == 6






def test_strona179(page: Page):
    page.goto("https://qapracticehub.com/")
    page.get_by_text("Forms", exact=True).click()

    checkboxes = page.locator("input[type='checkbox']").all()

    for checkbox in checkboxes:
        checkbox.evaluate("(element) => element.checked = true")

    for i in range(2, 6):
        checkboxes[i].evaluate("(element) => element.checked = false")


    for i in range(7, 10):
        checkboxes[i].evaluate("(element) => element.checked = false")


    for i in range(12, 16):
        checkboxes[i].evaluate("(element) => element.checked = false")


    assert page.locator("input[type='checkbox']:checked").count() == 5




def test_strona180(page: Page):
    page.goto("https://qapracticehub.com/")
    page.get_by_text("Forms", exact=True).click()

    checkboxes = page.locator("input[type='checkbox']").all()

    for checkbox in checkboxes:
        checkbox.evaluate("(element) => element.checked = true")

    for i in range(0, 6):
        checkboxes[i].evaluate("(element) => element.checked = false")


    for i in range(8, 11):
        checkboxes[i].evaluate("(element) => element.checked = false")



    assert page.locator("input[type='checkbox']:checked").count() == 7






def test_strona181(page: Page):
    page.goto("https://qapracticehub.com/")
    page.get_by_text("Forms", exact=True).click()

    checkboxes = page.locator("input[type='checkbox']").all()

    for checkbox in checkboxes:
        checkbox.evaluate("(element) => element.checked = true")

    for i in range(1, 4):
        checkboxes[i].evaluate("(element) => element.checked = false")


    for i in range(5, 9):
        checkboxes[i].evaluate("(element) => element.checked = false")


    for i in range(11, 14):
        checkboxes[i].evaluate("(element) => element.checked = false")


    assert page.locator("input[type='checkbox']:checked").count() == 6





def test_strona182(page: Page):
    page.goto("https://qapracticehub.com/")
    page.get_by_text("Forms", exact=True).click()

    checkboxes = page.locator("input[type='checkbox']").all()

    for checkbox in checkboxes:
        checkbox.evaluate("(element) => element.checked = true")

    for i in range(0, 3):
        checkboxes[i].evaluate("(element) => element.checked = false")


    for i in range(4, 8):
        checkboxes[i].evaluate("(element) => element.checked = false")


    for i in range(10, 13):
        checkboxes[i].evaluate("(element) => element.checked = false")


    page.locator("input[type='checkbox']").nth(15).evaluate("(element) => element.checked = false")

    assert page.locator("input[type='checkbox']:checked").count() == 5








def test_strona183(page: Page):
    page.goto("https://qapracticehub.com/")
    page.get_by_text("Forms", exact=True).click()

    checkboxes = page.locator("input[type='checkbox']").all()

    for checkbox in checkboxes:
        checkbox.evaluate("(element) => element.checked = true")

    page.locator("input[type='checkbox']").nth(0).evaluate("(element) => element.checked = false")

    page.locator("input[type='checkbox']").nth(5).evaluate("(element) => element.checked = false")

    page.locator("input[type='checkbox']").nth(10).evaluate("(element) => element.checked = false")

    page.locator("input[type='checkbox']").nth(15).evaluate("(element) => element.checked = false")

    assert page.locator("input[type='checkbox']:checked").count() == 12






def test_strona184(page: Page):
    page.goto("https://qapracticehub.com/")
    page.get_by_text("Forms", exact=True).click()

    checkboxes = page.locator("input[type='checkbox']").all()

    for checkbox in checkboxes:
        checkbox.evaluate("(element) => element.checked = true")

    page.locator("input[type='checkbox']").nth(1).evaluate("(element) => element.checked = false")

    page.locator("input[type='checkbox']").nth(4).evaluate("(element) => element.checked = false")

    page.locator("input[type='checkbox']").nth(10).evaluate("(element) => element.checked = false")

    page.locator("input[type='checkbox']").nth(7).evaluate("(element) => element.checked = false")

    page.locator("input[type='checkbox']").nth(13).evaluate("(element) => element.checked = false")

    assert page.locator("input[type='checkbox']:checked").count() == 11





def test_strona185(page: Page):
    page.goto("https://qapracticehub.com/")
    page.get_by_text("Forms", exact=True).click()

    checkboxes = page.locator("input[type='checkbox']").all()

    for checkbox in checkboxes:
        checkbox.evaluate("(element) => element.checked = true")

    page.locator("input[type='checkbox']").nth(2).evaluate("(element) => element.checked = false")

    page.locator("input[type='checkbox']").nth(5).evaluate("(element) => element.checked = false")

    page.locator("input[type='checkbox']").nth(8).evaluate("(element) => element.checked = false")

    page.locator("input[type='checkbox']").nth(11).evaluate("(element) => element.checked = false")

    page.locator("input[type='checkbox']").nth(14).evaluate("(element) => element.checked = false")

    assert page.locator("input[type='checkbox']:checked").count() == 11





def test_strona186(page: Page):
    page.goto("https://qapracticehub.com/")
    page.get_by_text("Forms", exact=True).click()

    checkboxes = page.locator("input[type='checkbox']").all()

    for checkbox in checkboxes:
        checkbox.evaluate("(element) => element.checked = true")

    for i in range(0, 16, 3):
        checkboxes[i].evaluate("(element) => element.checked = false")

    assert page.locator("input[type='checkbox']:checked").count() == 10




def test_strona187(page: Page):
    page.goto("https://qapracticehub.com/")
    page.get_by_text("Forms", exact=True).click()

    checkboxes = page.locator("input[type='checkbox']").all()

    for checkbox in checkboxes:
        checkbox.evaluate("(element) => element.checked = true")

    for i in range(1, 14, 3):
        checkboxes[i].evaluate("(element) => element.checked = false")

    assert page.locator("input[type='checkbox']:checked").count() == 11






def test_strona188(page: Page):
    page.goto("https://qapracticehub.com/")
    page.get_by_text("Forms", exact=True).click()

    checkboxes = page.locator("input[type='checkbox']").all()

    for checkbox in checkboxes:
        checkbox.evaluate("(element) => element.checked = true")

    for i in range(0, 15, 2):
        checkboxes[i].evaluate("(element) => element.checked = false")

    assert page.locator("input[type='checkbox']:checked").count() == 8






def test_strona189(page: Page):
    page.goto("https://qapracticehub.com/")
    page.get_by_text("Forms", exact=True).click()

    checkboxes = page.locator("input[type='checkbox']").all()

    for checkbox in checkboxes:
        checkbox.evaluate("(element) => element.checked = true")

    for i in range(1, 16, 2):
        checkboxes[i].evaluate("(element) => element.checked = false")

    assert page.locator("input[type='checkbox']:checked").count() == 8







def test_strona190(page: Page):
    page.goto("https://qapracticehub.com/")
    page.get_by_text("Forms", exact=True).click()

    checkboxes = page.locator("input[type='checkbox']").all()

    for checkbox in checkboxes:
        checkbox.evaluate("(element) => element.checked = true")

    for i in range(0, 4):
        checkboxes[i].evaluate("(element) => element.checked = false")

    for i in range(12, 16):
        checkboxes[i].evaluate("(element) => element.checked = false")

    assert page.locator("input[type='checkbox']:checked").count() == 8




def test_strona191(page: Page):
    page.goto("https://qapracticehub.com/")
    page.get_by_text("Forms", exact=True).click()

    checkboxes = page.locator("input[type='checkbox']").all()

    for checkbox in checkboxes:
        checkbox.evaluate("(element) => element.checked = true")

    for i in range(2, 7):
        checkboxes[i].evaluate("(element) => element.checked = false")

    for i in range(9, 13):
        checkboxes[i].evaluate("(element) => element.checked = false")

    assert page.locator("input[type='checkbox']:checked").count() == 7




def test_strona192(page: Page):
    page.goto("https://qapracticehub.com/")
    page.get_by_text("Forms", exact=True).click()

    checkboxes = page.locator("input[type='checkbox']").all()

    for checkbox in checkboxes:
        checkbox.evaluate("(element) => element.checked = true")

    for i in range(0, 3):
        checkboxes[i].evaluate("(element) => element.checked = false")

    for i in range(5, 10):
        checkboxes[i].evaluate("(element) => element.checked = false")

    for i in range(12, 16):
        checkboxes[i].evaluate("(element) => element.checked = false")


    assert page.locator("input[type='checkbox']:checked").count() == 4





def test_strona193(page: Page):
    page.goto("https://qapracticehub.com/")
    page.get_by_text("Forms", exact=True).click()

    checkboxes = page.locator("input[type='checkbox']").all()

    for checkbox in checkboxes:
        checkbox.evaluate("(element) => element.checked = true")

    for i in range(1, 5):
        checkboxes[i].evaluate("(element) => element.checked = false")

    for i in range(7, 11):
        checkboxes[i].evaluate("(element) => element.checked = false")

    for i in range(13, 16):
        checkboxes[i].evaluate("(element) => element.checked = false")


    assert page.locator("input[type='checkbox']:checked").count() == 5








def test_strona194(page: Page):
    page.goto("https://qapracticehub.com/")
    page.get_by_text("Forms", exact=True).click()

    checkboxes = page.locator("input[type='checkbox']").all()

    for checkbox in checkboxes:
        checkbox.evaluate("(element) => element.checked = true")

    for i in range(0, 5):
        checkboxes[i].evaluate("(element) => element.checked = false")

    for i in range(6, 9):
        checkboxes[i].evaluate("(element) => element.checked = false")

    for i in range(10, 13):
        checkboxes[i].evaluate("(element) => element.checked = false")

    page.locator("input[type='checkbox']").nth(15).evaluate("(element) => element.checked = false")


    assert page.locator("input[type='checkbox']:checked").count() == 4






def test_strona195(page: Page):
    page.goto("https://qapracticehub.com/")
    page.get_by_text("Forms", exact=True).click()

    checkboxes = page.locator("input[type='checkbox']").all()

    for checkbox in checkboxes:
        checkbox.evaluate("(element) => element.checked = true")

    for i in range(0, 4):
        checkboxes[i].evaluate("(element) => element.checked = false")

    for i in range(5, 9):
        checkboxes[i].evaluate("(element) => element.checked = false")

    for i in range(10, 14):
        checkboxes[i].evaluate("(element) => element.checked = false")

    page.locator("input[type='checkbox']").nth(15).evaluate("(element) => element.checked = false")


    assert page.locator("input[type='checkbox']:checked").count() == 3






def test_strona196(page: Page):
    page.goto("https://qapracticehub.com/")
    page.get_by_text("Forms", exact=True).click()

    checkboxes = page.locator("input[type='checkbox']").all()

    for checkbox in checkboxes:
        checkbox.evaluate("(element) => element.checked = true")

    for i in range(0, 13, 4):
        checkboxes[i].evaluate("(element) => element.checked = false")

    for i in range(2, 15, 4):
        checkboxes[i].evaluate("(element) => element.checked = false")


    assert page.locator("input[type='checkbox']:checked").count() == 8






def test_strona197(page: Page):
    page.goto("https://qapracticehub.com/")
    page.get_by_text("Forms", exact=True).click()

    checkboxes = page.locator("input[type='checkbox']").all()

    for checkbox in checkboxes:
        checkbox.evaluate("(element) => element.checked = true")

    for i in range(1, 14, 4):
        checkboxes[i].evaluate("(element) => element.checked = false")

    for i in range(3, 16, 4):
        checkboxes[i].evaluate("(element) => element.checked = false")


    assert page.locator("input[type='checkbox']:checked").count() == 8






def test_strona198(page: Page):
    page.goto("https://qapracticehub.com/")
    page.get_by_text("Forms", exact=True).click()

    checkboxes = page.locator("input[type='checkbox']").all()

    for checkbox in checkboxes:
        checkbox.evaluate("(element) => element.checked = true")

    for i in range(0, 16, 3):
        checkboxes[i].evaluate("(element) => element.checked = false")

    for i in range(1, 14, 4):
        checkboxes[i].evaluate("(element) => element.checked = false")


    assert page.locator("input[type='checkbox']:checked").count() == 7





def test_strona199(page: Page):
    page.goto("https://qapracticehub.com/")
    page.get_by_text("Forms", exact=True).click()

    checkboxes = page.locator("input[type='checkbox']").all()

    for checkbox in checkboxes:
        checkbox.evaluate("(element) => element.checked = true")

    for i in range(0, 15, 2):
        checkboxes[i].evaluate("(element) => element.checked = false")

    for i in range(0, 16, 3):
        checkboxes[i].evaluate("(element) => element.checked = false")


    assert page.locator("input[type='checkbox']:checked").count() == 5




def test_strona200(page: Page):
    page.goto("https://qapracticehub.com/")
    page.get_by_text("Forms", exact=True).click()

    checkboxes = page.locator("input[type='checkbox']").all()

    for checkbox in checkboxes:
        checkbox.evaluate("(element) => element.checked = true")

    for i in range(1, 6):
        checkboxes[i].evaluate("(element) => element.checked = false")

    for i in range(4, 9):
        checkboxes[i].evaluate("(element) => element.checked = false")

    for i in range(8, 13):
        checkboxes[i].evaluate("(element) => element.checked = false")


    assert page.locator("input[type='checkbox']:checked").count() == 4





def test_strona201(page: Page):
    page.goto("https://qapracticehub.com/")
    page.get_by_text("Forms", exact=True).click()

    checkboxes = page.locator("input[type='radio']")

    print(checkboxes.count())






def test_strona202(page: Page):
    page.goto("https://qapracticehub.com/")
    page.get_by_text("Forms", exact=True).click()

    checkboxes = page.locator("input[type='radio']").first

    expect(checkboxes).not_to_be_checked()




def test_strona203(page: Page):
    page.goto("https://qapracticehub.com/")
    page.get_by_text("Forms", exact=True).click()

    checkboxes = page.locator("input[type='radio']").last

    expect(checkboxes).not_to_be_checked()




def test_strona204(page: Page):
    page.goto("https://qapracticehub.com/")
    page.get_by_text("Forms", exact=True).click()

    radio_button = page.locator("input[type='radio']").nth(2)

    expect(radio_button).not_to_be_checked()



def test_strona205(page: Page):
    page.goto("https://qapracticehub.com/")
    page.get_by_text("Forms", exact=True).click()

    radio_button = page.locator("input[type='radio']").nth(0)

    expect(radio_button).not_to_be_checked()



def test_strona206(page: Page):
    page.goto("https://qapracticehub.com/")
    page.get_by_text("Forms", exact=True).click()

    radio_button = page.locator("input[type='radio']")

    print(radio_button.count())

    assert page.locator("input[type='radio']").count() > 0


def test_strona207(page: Page):
    page.goto("https://qapracticehub.com/")
    page.get_by_text("Forms", exact=True).click()

    radio_button = page.locator("input[type='radio']").nth(1)

    print(radio_button)

    expect(radio_button).to_have_count(1)




def test_strona208(page: Page):
    page.goto("https://qapracticehub.com/")
    page.get_by_text("Forms", exact=True).click()

    radio_button = page.locator("input[type='radio'][value='male']")

    print(radio_button)

    assert page.locator("input[type='radio'][value='male']").count() == 1





def test_strona209(page: Page):
    page.goto("https://qapracticehub.com/")
    page.get_by_text("Forms", exact=True).click()

    radio_button = page.locator("#gender-male")

    print(radio_button)

    expect(radio_button).to_have_count(1)
    expect(radio_button).not_to_be_checked()





def test_strona210(page: Page):
    page.goto("https://qapracticehub.com/")
    page.get_by_text("Forms", exact=True).click()

    radio_button = page.locator("#gender-male")

    print(radio_button)

    assert radio_button.get_attribute("value") == "male"





def test_strona211(page: Page):
    page.goto("https://qapracticehub.com/")
    page.get_by_text("Forms", exact=True).click()

    radio_button = page.locator("#gender-male")

    print(radio_button)

    assert radio_button.get_attribute("id") == "gender-male"





def test_strona212(page: Page):
    page.goto("https://qapracticehub.com/")
    page.get_by_text("Forms", exact=True).click()

    radio_button = page.locator("#gender-male")

    print(radio_button)

    assert radio_button.get_attribute("name") == "gender"



def test_strona213(page: Page):
    page.goto("https://qapracticehub.com/")
    page.get_by_text("Forms", exact=True).click()

    radio_button = page.locator("#gender-male")

    print(radio_button)

    assert radio_button.get_attribute("type") == "radio"




def test_strona214(page: Page):
    page.goto("https://qapracticehub.com/")
    page.get_by_text("Forms", exact=True).click()

    radio_button = page.locator("#gender-male")

    print(radio_button)

    expect(radio_button).to_be_hidden()




def test_strona215(page: Page):
    page.goto("https://qapracticehub.com/")
    page.get_by_text("Forms", exact=True).click()

    radio_button = page.locator("#gender-male")

    print(radio_button)

    expect(radio_button).to_be_enabled()




def test_strona216(page: Page):
    page.goto("https://qapracticehub.com/")
    page.get_by_text("Forms", exact=True).click()

    radio_button = page.locator("#gender-male")

    print(radio_button)

    expect(radio_button).not_to_be_disabled()





def test_strona217(page: Page):
    page.goto("https://qapracticehub.com/")
    page.get_by_text("Forms", exact=True).click()

    radio_button = page.locator("#gender-male")

    print(radio_button)

    assert radio_button.get_attribute("data-testid") == "gender-male"





def test_strona218(page: Page):
    page.goto("https://qapracticehub.com/")
    page.get_by_text("Forms", exact=True).click()

    radio_button = page.locator("input[type='radio']").nth(0)

    print(radio_button)

    assert radio_button.get_attribute("value") == "male"

    expect(radio_button).not_to_be_checked()





def test_strona219(page: Page):
    page.goto("https://qapracticehub.com/")
    page.get_by_text("Forms", exact=True).click()

    radio_button = page.locator("input[type='radio']").nth(1)

    print(radio_button)

    assert radio_button.get_attribute("value") == "female"

    expect(radio_button).not_to_be_checked()





def test_strona220(page: Page):
    page.goto("https://qapracticehub.com/")
    page.get_by_text("Forms", exact=True).click()

    radio_button = page.locator("input[type='radio'][name='gender']")

    print(radio_button)

    assert page.locator("input[type='radio'][name='gender']").count() == 3




def test_strona221(page: Page):
    page.goto("https://qapracticehub.com/")
    page.get_by_text("Forms", exact=True).click()

    radio_button = page.locator("input[type='radio']").nth(2)
    radio_button = page.locator("input[type='radio'][name='gender']")

    print(radio_button)

    assert page.locator("input[type='radio'][name='gender']").count() == 3




def test_strona222(page: Page):
    page.goto("https://qapracticehub.com/")
    page.get_by_text("Forms", exact=True).click()

    radio_button = page.locator("input[type='radio'][name='gender']").nth(2)

    print(radio_button)

    assert radio_button.get_attribute("value") == "other"

    expect(radio_button).not_to_be_checked()





def test_strona223(page: Page):
    page.goto("https://qapracticehub.com/")
    page.get_by_text("Forms", exact=True).click()

    radio_button = page.locator("input[type='radio'][name='gender']").nth(2)

    print(radio_button)

    assert radio_button.get_attribute("id") == "gender-other"

    assert page.locator("#gender-other").count() == 1




def test_strona224(page: Page):
    page.goto("https://qapracticehub.com/")
    page.get_by_text("Forms", exact=True).click()

    assert page.locator("select").count() > 0




def test_strona225(page: Page):
    page.goto("https://qapracticehub.com/")
    page.get_by_text("Forms", exact=True).click()

    dropdown = page.locator("select").nth(0)
    print(dropdown)

    dropdown.select_option("pl")

    expect(dropdown).to_have_value("pl")




def test_strona226(page: Page):
    page.goto("https://qapracticehub.com/")
    page.get_by_text("Forms", exact=True).click()

    dropdown = page.locator("select").nth(0)
    print(dropdown)

    dropdown.select_option("de")

    expect(dropdown).to_have_value("de")

    dropdown.select_option("fr")

    expect(dropdown).to_have_value("fr")





def test_strona227(page: Page):
    page.goto("https://qapracticehub.com/")
    page.get_by_text("Forms", exact=True).click()

    dropdown = page.locator("select").nth(1)
    print(dropdown)

    expect(dropdown).to_be_hidden()

    assert page.locator("select").count() == 6









def test_strona228(page: Page):
    page.goto("https://qapracticehub.com/")
    page.get_by_text("Forms", exact=True).click()

    dropdown = page.locator("#country-select")
    print(dropdown)

    assert dropdown.get_attribute("id") == "country-select"

    assert page.locator("#country-select").count() == 1

    expect(dropdown).to_be_hidden()




def test_strona229(page: Page):
    page.goto("https://qapracticehub.com/")
    page.get_by_text("Forms", exact=True).click()

    assert page.locator("input[type='email']").count() == 4

    email = page.locator("input[type='email']").first

    assert email.get_attribute("id") == "email-input"

    expect(email).to_be_hidden()

    assert email.get_attribute("type") == "email"



def test_strona230(page: Page):
    page.goto("https://qapracticehub.com/")
    page.get_by_text("Forms", exact=True).click()

    pole = page.locator("#email-input")

    assert page.locator("#email-input").count() == 1

    assert pole.get_attribute("placeholder") == "you@example.com"

    assert pole.get_attribute("name") == "email"

    expect(pole).to_be_hidden()



def test_strona231(page: Page):
    page.goto("https://qapracticehub.com/")
    page.get_by_text("Forms", exact=True).click()

    przycisk_logowania = page.locator("#login-submit")

    expect(przycisk_logowania).to_be_visible()
    expect(przycisk_logowania).to_be_enabled()




def test_strona232(page: Page):
    page.goto("https://qapracticehub.com/")
    page.get_by_text("Forms", exact=True).click()

    page.locator("#login-username").fill("tester")

    page.locator("#login-password").fill("password123")

    page.locator("#login-submit").click()

    expect(page.locator("body")).to_contain_text("Login successful")




def test_strona233(page: Page):
    page.goto("https://qapracticehub.com/")
    page.get_by_text("Forms", exact=True).click()

    page.locator("#login-username").fill("tester")

    page.locator("#login-password").fill("zlehaslo123")

    page.locator("#login-submit").click()

    expect(page.locator("body")).to_contain_text("Invalid credentials")





import pytest

@pytest.fixture
def formularz(page: Page):
    page.goto("https://qapracticehub.com/")
    page.get_by_text("Forms", exact=True).click()
    return page


def test_strona234(formularz):
    expect(formularz.locator("#login-submit")).to_be_visible()



def test_strona235a(formularz):
    expect(formularz.locator("#login-submit")).to_be_visible()

def test_strona235b(formularz):
    expect(formularz.locator("#register-submit")).to_be_visible()



@pytest.mark.parametrize("haslo", ["password123", "zlehaslo", "abc"])
def test_strona236(formularz, haslo):
    formularz.locator("#login-username").fill("tester")
    formularz.locator("#login-password").fill(haslo)

    expect(formularz.locator("#login-password")).to_have_value(haslo)



@pytest.mark.parametrize("haslo", ["password123", "zlehaslo", "abc"])
def test_strona237(formularz, haslo):
    formularz.locator("#login-username").fill("tester")
    formularz.locator("#login-password").fill(haslo)

    if haslo == "password123":
        expect(formularz.locator("#login-password")).to_have_value("password123")
    else:
        expect(formularz.locator("#login-password")).to_have_value(haslo)




@pytest.mark.parametrize(
    "login, haslo, oczekiwany_tekst",
    [
        ("tester", "password123", "Login successful"),
        ("tester", "zlehaslo123", "Invalid credentials")
    ]
)
def test_strona238(formularz, login, haslo, oczekiwany_tekst):
    formularz.locator("#login-username").fill(login)
    formularz.locator("#login-password").fill(haslo)

    formularz.locator("#login-submit").click()

    expect(formularz.locator("body")).to_contain_text(oczekiwany_tekst)



@pytest.mark.parametrize(
    "login, haslo, oczekiwany_tekst",
    [
        ("tester", "abc", "Invalid credentials"),
        ("tester", "123", "Invalid credentials"),
        ("tester", "zlehaslo", "Invalid credentials")
    ]
)
def test_strona239(formularz, login, haslo, oczekiwany_tekst):
    formularz.locator("#login-username").fill(login)
    formularz.locator("#login-password").fill(haslo)

    formularz.locator("#login-submit").click()

    expect(formularz.locator("body")).to_contain_text(oczekiwany_tekst)





@pytest.mark.parametrize("login", ["adam", "user123", "xyz"])
def test_strona240(formularz, login):
    formularz.locator("#login-username").fill(login)
    formularz.locator("#login-password").fill("password123")

    formularz.locator("#login-submit").click()

    expect(formularz.locator("body")).to_contain_text("Invalid credentials")




@pytest.mark.parametrize("login", ["adam", "user123", "tester"])
def test_strona241(formularz, login):
    formularz.locator("#login-username").fill(login)

    expect(formularz.locator("#login-username")).to_have_value(login)






@pytest.mark.parametrize(
    "login, haslo",
    [
        ("adam", "abc"),
        ("tester", "password123")
    ]
)
def test_strona242(formularz, login, haslo):
    formularz.locator("#login-username").fill(login)
    formularz.locator("#login-password").fill(haslo)

    expect(formularz.locator("#login-username")).to_have_value(login)
    expect(formularz.locator("#login-password")).to_have_value(haslo)





@pytest.mark.parametrize(
    "login, haslo, wynik",
    [
        ("adam", "abc", "Invalid credentials"),
        ("tester", "password123", "Login successful")
    ]
)
def test_strona243(formularz, login, haslo, wynik):
    formularz.locator("#login-username").fill(login)
    formularz.locator("#login-password").fill(haslo)

    formularz.locator("#login-submit").click()

    expect(formularz.locator("body")).to_contain_text(wynik)




@pytest.mark.parametrize("email", ["adam@example.com", "test@example.com", "user123@example.com"])
def test_strona244(formularz, email):
    formularz.locator("input[type='email']").nth(1).fill(email)

    expect(formularz.locator("input[type='email']").nth(1)).to_have_value(email)




def test_strona245(formularz):
    expect(formularz.locator("#reg-email")).to_have_attribute("type", "email")



def test_strona246(formularz):
    expect(formularz.locator("#reg-email")).to_be_enabled()


def test_strona247(formularz):
    expect(formularz.locator("#register-submit")).to_be_enabled()



def test_strona248(formularz):
    expect(formularz.locator("#register-submit")).to_have_attribute("type", "submit")



def test_strona249(formularz):
    expect(formularz.locator("input[type='email']")).to_have_count(4)



def test_strona250(formularz):
    formularz.locator("#reg-email").fill("tester@example.com")

    expect(formularz.locator("#reg-email")).to_have_value("tester@example.com")
    expect(formularz.locator("#reg-email")).to_be_visible()
    expect(formularz.locator("#reg-email")).to_be_enabled()