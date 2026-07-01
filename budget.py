def safe_input(prompt):
    while True:
        try:
            user_input = input(prompt)
            number = int(user_input)
            return number
        except ValueError:
            print("❌ Ошибка! Нужно ввести ЧИСЛО. Попробуйте еще раз.")
def get_income():
    print("Введите количество источников пополнения семейного бюджета>>>")
    sources = safe_input(">>>")
    total = 0
    for i in range(1, sources + 1):
        print("Введите сумму дохода номер", i)
        amount = safe_input(">>>")
        total += amount
    return total

def get_expenses():
    print("Введите количество расходов>>>")
    sources = safe_input(">>>")
    total = 0
    for i in range(1, sources + 1):
        print("Введите сумму расхода номер", i)
        amount = safe_input(">>>")
        total += amount
    return total

def verify_data_russian(total_income, total_expenses):
        while True:
            if total_income > total_expenses:
                print("Доходы превышают расходы.")
            elif total_expenses > total_income:
                print("Расходы превышают доходы.")
            else:
                print("Доходы равны расходам.")

            print("Данные верны? (1 - да, 0 - нет)")
            is_data_verified = safe_input(">>>")

            if is_data_verified == 1:
                print("Тогда продолжим.")
                return total_income, total_expenses
            else:
                print("Давайте введем данные заново.")
                total_income = get_income()
                total_expenses = get_expenses()
                print("Итак, сумма всех доходов —", total_income)
                print("А расходов —", total_expenses)
            print("Данные верны? (1 - да, 0 - нет)")
            is_data_verified = safe_input(">>>")


def verify_data_english(total_income, total_expenses):
    while True:
        if total_income > total_expenses:
            print("Income exceeds expenses.")
        elif total_expenses > total_income:
            print("Expenses exceed income.")
        else:
            print("Income equals expenses.")

        print("Is the data correct? (1 - yes, 0 - no)")
        is_data_verified = safe_input(">>>")

        if is_data_verified == 1:
            print("Then let's continue.")
            return total_income, total_expenses
        else:
            print("Let's enter the data again.")
            total_income = get_income()
            total_expenses = get_expenses()
            print("So the total income is", total_income)
            print("And the expenses are", total_expenses)


print("Здравствуйте. Выберите язык: напишите 1, если русский, напишите 2, если английский. Писать после трех знаков >")
print("Hello. Choose a language: write 1, if Russian, write 2, if English. Write after three characters >")
program_running = 1
while program_running > 0:
    language_choice = 0
    language_choice = safe_input(">>>")
    if language_choice == 1:
        print("Хорошо")
        print("Здравствуйте это счетчик бюджета. Я понимаю только цифры, так что не пытайтесь писать словами.")
        print("Если вы здесь впервые напишите 1 после'>>>', если нет напишите 0")
        is_first_time = 0
        is_first_time = safe_input(">>>")
        if is_first_time == 1:
            print("Отлично, давйте пройдем простое обучение")
            print("Я не понимаю слов, только цифры")
            print("Писать ответ нужно только в зонах после трех знаков >")
            print("На этом все, удачи")
        elif is_first_time == 0:
            print("Хорошо")
        income_sources = safe_input("Введите количество источников пополнения семейного бюджета>>>")
        counter = 1
        total_income = 0
        while income_sources > 0:
            print("Введите сумму дохода номер", counter)
            zar1 = safe_input(">>>")
            counter = counter + 1
            total_income = total_income + zar1
            income_sources = income_sources - 1

        expense_sources = safe_input("Введите количество расходов>>>")
        counter = 1
        total_expenses = 0
        while expense_sources > 0:
            print("Введите сумму дохода номер", counter)
            ras1 = safe_input(">>>")
            counter = counter + 1
            total_expenses = total_expenses + ras1
            expense_sources = expense_sources - 1

        print("Итак сумма всех доходов -", total_income)
        print("А расходов -", total_expenses)
        is_data_correct = 1

        total_income, total_expenses = verify_data_russian(total_income, total_expenses)

        print("Теперь давайте добавим ЖКХ")
        utilities = 0
        utilities = safe_input("Введите сумму>>>")
        print("")
        rainy_day_percent = 0
        rez2 = 0
        rez3 = 00
        rainy_day_amount = 0
        balance = total_income - total_expenses
        after_rainy_day = 0
        print(
            "Вы хотите отложить часть прибыли на черный день(если да то в следующей строке напишите 1, если нет то 0)")
        rez2 = safe_input(">>>")
        if rez2 == 1:
            print("Отлично")
            print("Теперь решим как вы хотите откладывать")
            print("Если вы хотите откладывать процент прибыли то в следующей строке напишите 1, если сумму то 2")
            rez3 = safe_input(">>>")
            if rez3 == 1:
                rainy_day_percent = safe_input("Введите процент откладывания>>>")
                proz1 = balance / 100
                rainy_day_savings = proz1 * rainy_day_percent
                after_rainy_day = balance - rainy_day_savings
            elif rez3 == 2:
                rainy_day_amount = safe_input("Введите сумму отклаывания>>>")
                after_rainy_day = balance - rainy_day_amount
                rainy_day_savings = rainy_day_amount
            rez2 = 0
        elif rez2 == 0:
            print("Жаль")

        print("Итак, у вас осталось ", after_rainy_day, " рублей")

        print("Итак, решим будем ли мы откладвать во вклад(если да то напишите 1 в следующей строке, если нет то напишите 0)")
        want_deposit = 0
        want_deposit = safe_input(">>>")
        if want_deposit == 0:
            print("Жаль")
            after_deposit = balance
        if want_deposit == 1:
            print("Отлично")
            print("Теперь решим как будем откладывать(если процентом то пишите 1, если суммой то 2)")
            deposit_method = 0
            deposit_method = safe_input(">>>")
            if deposit_method == 1:
                print("Отлично")
                deposit_value = 0
                deposit_value = safe_input("Введите процент откладывания>>>")
                proz2 = balance / 100
                deposit_amount = proz2 * deposit_value
                after_deposit = after_rainy_day - deposit_amount
            elif deposit_method == 2:
                print("Отлично")
                deposit_value = 0
                deposit_value = safe_input(">>>")
                deposit_amount = deposit_value
                after_deposit = after_rainy_day - deposit_value
            print("Итак теперь у вас осталось", after_deposit, "рублей")

        print("Хотите откладывать на отпуск?(если да то напишите вследующей строке 1, если нет то напишите 0)")
        want_vacation = 0
        want_vacation = safe_input(">>>")
        if want_vacation == 1:
            print("Как будем откладывать?(в следующей строке напишите 1 если процентом, если суммой то напишите 2)")
            vacation_method = 0
            vacation_method = safe_input(">>>")
            if vacation_method == 1:
                print("Хорошо")
                vacation_value = 0
                vacation_value = safe_input("Введите процент откладывания>>>")
                proz4 = balance / 100
                vacation_savings = proz4 * vacation_value
                after_vacation = after_deposit - vacation_savings
                print("У вас осталось", after_vacation, "рублей")
            elif vacation_method == 2:
                print("Хорошо")
                vacation_value = 0
                vacation_value = safe_input("Введиту сумму которую хотите отложить>>>")
                vacation_savings = vacation_value
                after_vacation = after_deposit - vacation_value
            print("Итак у вас осталось", after_vacation, "рублей")
        if want_vacation == 0:
            print("Ну ладно")

        print("Итак самое важное мы закончили еще есть дополнительные траты?(если да то напишите сколько трат, если нет то напишите 0")
        additional_goals = 0
        additional_goals = safe_input(">>>")
        if additional_goals > 0:
            print("Ну давай посмотрим")
            while additional_goals > 0:
                print("Как откладываем эту трату?(если процентом то в следующей строке напишите 1, если суммой то 2)")
                additional_method = 0
                additional_method = safe_input(">>>")
                if additional_method == 1:
                    additional_value = 0
                    additional_value = safe_input("Введите процент>>>")
                    proz11 = balance / 100
                    additional_savings = proz11 * additional_value
                    after_additional = after_vacation - additional_savings
                elif additional_method == 2:
                    additional_value = 0
                    additional_value = safe_input("Введите сумму траты>>>")
                    additional_savings = additional_value
                    after_additional = after_vacation - additional_value
                additional_goals = additional_goals - 1
        print("Итак мы уже заканчиваем")
        print("На сколько месяцев вперед мне посчитать вам бюджет семьи?")
        months = 0
        months = safe_input(">>>")
        if months > 0:
            print("Принято")
        else:
            print("Ошибка, введите число больше 0")
            error_loop = 1
            while error_loop > 0:
                months = safe_input(">>>")
                if months > 0:
                    error_loop = error_loop - 1
                    print("Принято")
                else:
                    print("Ошибка, введите число больше 0")
        print("Подводим итог")
        total_income_months = total_income * months
        print("За данное время вы заработаете", total_income_months, "рублей")
        total_expenses_and_savings = total_expenses + utilities + rainy_day_savings + deposit_amount + vacation_savings + additional_savings
        total_spent_months = total_expenses_and_savings * months
        print("За это время вы потратите", total_spent_months, "рублей")
        deposit_savings_months = deposit_amount * months
        print("Однако в этих тратах есть и свои плюсы. Ваш вклад пополнится на", deposit_savings_months, "рублей")
        vacation_savings_months = vacation_savings * months
        print("На отпуск вы накопите", vacation_savings_months, "рублей")
        rainy_day_savings_months = rainy_day_savings * months
        print("На черный день вы накопите", rainy_day_savings_months, "рублей")

        print("Хотите посчитаю прибыль со вклада? Если да то напишите 1, если нет то напишите 0.")
        is_first_time = 0
        is_first_time = safe_input(">>>")
        if is_first_time == 0:
            print("До свидания")
        elif is_first_time == 1:
            otv101 = 0
            otv101 = safe_input("Введие процент дохода в месяц>>>")
            deposit_monthly_income = deposit_amount / 100
            deposit_monthly_percent = deposit_monthly_income * otv101
            deposit_total_income = deposit_monthly_percent * months
            print("Вы заработаете на вкладе", deposit_total_income, "рублей")
            print("На этом все, до свидания.")
            language_choice = 0
    elif language_choice == 2:
        print("Good")
        print("Hello, this is a budget counter. I only understand numbers, so don't try to write in words.")
        print("If this is your first time here, write 1 after '>>>', if not, write 0.")
        is_first_time = 0
        is_first_time = safe_input(">>>")
        if is_first_time == 1:
            print("Great, let's go through a simple training")
            print("I don't understand the words, just the numbers.")
            print("You only need to write the answer in the zones after three characters >")
            print("That's it, good luck.")
        elif is_first_time == 0:
            print("Well")
        income_sources = safe_input("Enter the number of sources of replenishment of the family budget>>>")
        counter = 1
        total_income = 0
        while income_sources > 0:
            print("Enter the amount of income number", counter)
            zar1 = safe_input(">>>")
            counter = counter + 1
            total_income = total_income + zar1
            income_sources = income_sources - 1

        expense_sources = safe_input("Enter the number of expenses>>>")
        counter = 1
        total_expenses = 0
        while expense_sources > 0:
            print("Enter the amount of the expense number", counter)
            ras1 = safe_input(">>>")
            counter = counter + 1
            total_expenses = total_expenses + ras1
            expense_sources = expense_sources - 1

        print("So the total_income of all income -", total_income)
        print("And the expenses -", total_expenses)
        is_data_correct = 1

        total_income, total_expenses = verify_data_english(total_income, total_expenses)

        print("Now let's add housing and communal services")
        utilities = 0
        utilities = safe_input("Enter the amount>>>")
        print("")
        rainy_day_percent = 0
        rez2 = 0
        rez3 = 00
        rainy_day_amount = 0
        balance = total_income - total_expenses
        after_rainy_day = 0
        print("Do you want to set aside part of the profit for a rainy day (if so, write 1 in the next line, if not, then 0)")
        rez2 = safe_input(">>>")
        if rez2 == 1:
            print("Absolutely")
            print("Now let's decide how you want to delay")
            print("If you want to save a percentage of the profit, then write 1 in the next line, if the amount is 2")
            rez3 = safe_input(">>>")
            if rez3 == 1:
                rainy_day_percent = safe_input("Enter the postponement percentage>>>")
                proz1 = balance / 100
                rainy_day_savings = proz1 * rainy_day_percent
                after_rainy_day = balance - rainy_day_savings
            elif rez3 == 2:
                rainy_day_amount = safe_input("Enter the withdrawal amount>>>")
                after_rainy_day = balance - rainy_day_amount
                rainy_day_savings = rainy_day_amount
            rez2 = 0
        elif rez2 == 0:
            print("Sorry")

        print("So you're left with ", after_rainy_day, " rubles'")

        print("So let's decide whether we will postpone the contribution (if so, write 1 in the next line, if not, write 0)")
        want_deposit = 0
        want_deposit = safe_input(">>>")
        if want_deposit == 0:
            print("Sorry")
            after_deposit = balance
        if want_deposit == 1:
            print("Great")
            print("Now let's decide how we will postpone (if with a percentage, then write 1, if with a total_income, then 2)")
            deposit_method = 0
            deposit_method = safe_input(">>>")
            if deposit_method == 1:
                print("Great")
                deposit_value = 0
                deposit_value = safe_input("Enter the postponement percentage>>>")
                proz2 = balance / 100
                deposit_amount = proz2 * deposit_value
                after_deposit = after_rainy_day - deposit_amount
            elif deposit_method == 2:
                print("Great")
                deposit_value = 0
                deposit_value = safe_input(">>>")
                deposit_amount = deposit_value
                after_deposit = after_rainy_day - deposit_value
            print("So now you're left with", after_deposit, "rubles'")

        print("Do you want to save for a vacation?(if yes, write 1 in the next line, if not, write 0)")
        want_vacation = 0
        want_vacation = safe_input(">>>")
        if want_vacation == 1:
            print("How are we going to postpone?(in the next line, write 1 if as a percentage, then write 2 if as a total_income)")
            vacation_method = 0
            vacation_method = safe_input(">>>")
            if vacation_method == 1:
                print("Well")
                vacation_value = 0
                vacation_value = safe_input("Enter the postponement percentage>>>")
                proz4 = balance / 100
                vacation_savings = proz4 * vacation_value
                after_vacation = after_deposit - vacation_savings
                print("So you're left with", after_vacation, "rubles'")
            elif vacation_method == 2:
                print("Well")
                vacation_value = 0
                vacation_value = safe_input("Enter the amount you want to set aside>>>")
                vacation_savings = vacation_value
                after_vacation = after_deposit - vacation_value
            print("So you're left with", after_vacation, "rubles'")
        if want_vacation == 0:
            print("Okay")

        print("So the most important thing is, are we done yet? Are there any additional expenses?(if yes, write how much money you spend, if not, write 0")
        additional_goals = 0
        additional_goals = safe_input(">>>")
        if additional_goals > 0:
            print("Well, let's see")
            while additional_goals > 0:
                print("Tell me how we postpone this expense.(if the percentage is 1, then in the next line, if the total_income is 2)")
                additional_method = 0
                additional_method = safe_input(">>>")
                if additional_method == 1:
                    additional_value = 0
                    additional_value = safe_input("Enter the percentage>>>")
                    proz11 = balance / 100
                    additional_savings = proz11 * additional_value
                    after_additional = after_vacation - additional_savings
                elif additional_method == 2:
                    additional_value = 0
                    additional_value = safe_input("Enter the amount spent>>>")
                    additional_savings = additional_value
                    after_additional = after_vacation - additional_value
                additional_goals = additional_goals - 1
        print("So we're already finishing up")
        print("How many months in advance should I calculate the family budget for you?")
        months = 0
        months = safe_input(">>>")
        if months > 0:
            print("Accepted")
        else:
            print("Error, enter the correct number")
            error_loop = 1
            while error_loop > 0:
                months = safe_input(">>>")
                if months > 0:
                    error_loop = error_loop - 1
                    print("Accepted")
                else:
                    print("Error, enter the correct number")
        print("To summarize")
        total_income_months = total_income * months
        print("During this time, you will earn", total_income_months, "rubles'")
        total_expenses_and_savings = total_expenses + utilities + rainy_day_savings + deposit_amount + vacation_savings + additional_savings
        total_spent_months = total_expenses_and_savings * months
        print("During this time, you will spend", total_spent_months, "rubles'")
        deposit_savings_months = deposit_amount * months
        print("However, these expenses have their advantages. Your contribution will be credited to", deposit_savings_months, "rubles'")
        vacation_savings_months = vacation_savings * months
        print("You'll save up for a vacation", vacation_savings_months, "rubles'")
        rainy_day_savings_months = rainy_day_savings * months
        print("You'll save up for a rainy day", rainy_day_savings_months, "rubles'")

        print("Would you like to calculate the profit from the deposit? If yes, write 1, if not, write 0.")
        is_first_time = 0
        is_first_time = safe_input(">>>")
        if is_first_time == 0:
            print("Goodbye")
        elif is_first_time == 1:
            otv101 = 0
            otv101 = safe_input("Enter the percentage of income per month>>>")
            deposit_monthly_income = deposit_amount / 100
            deposit_monthly_percent = deposit_monthly_income * otv101
            deposit_total_income = deposit_monthly_percent * months
            print("You will earn money on the contribution", deposit_total_income, "rubles'")
            print("That's it, goodbye..")
            language_choice = 0

    else:
        print("Ошибка при вводе. Напишите число или 1 или 2")
        print("Input error. Write a number or 1 or 2")
