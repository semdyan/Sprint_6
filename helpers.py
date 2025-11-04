def format_locators(locator_base, number):
    method, locator = locator_base
    locator = locator.format(number)
    return method, locator