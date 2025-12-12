import math # pyright: ignore[]

eq: str = f"{'='*5}"
menu_header: str = f"{eq} Calculator Main Menu {eq}"
main_menu: list[str] = ['Calculator','Settings','Exit']
running_app: bool = True
string_error_msg: str = "Error: user response is not a number"
quit_str: str = 'Enter (quit/q/exit/q) to cancel operation'
quit_list: list[str] = ['quit','q','exit','e']

settings_menu: list[str] = ['View Settings','Edit Settings','Return to Main Menu']
settings_header: str = f'{eq} Settings Menu {eq}'
settings_warning_msg: str = 'Warning User has Quit the current operation'
settings_view: list[str] = ['DECIMALS: Number of decimal to place for numbers = ']
default_float_value: int = 2
edit_calculator_header: str = f'{eq} Edit Calculator Settings Menu {eq}'

calculator_menu: list[str] = ['Add','Sub','Mul','Div','FloorDiv','Mod','Exp','Pow','Log','Return']
calculator_header: str = f'{eq} Arithmetic Menu {eq}'
saved_items: list[int|float] = []
rerun_header = f'{eq} Rerun Calculator Menu {eq}'
rerun_condition: list[str] = ['Yes','No']

reuse_header: str = f'{eq} Reuse Result Menu {eq}'
num_option: list[str] = ['num1','num2']
select_reuse_header: str = f'{eq} Select Reuse Operand Menu {eq}'
pow_list: list[str] = ['base','exp']
log_list: list[str] = ['base','num']

def addition_arithmetic():
    print(f'Message: Operation is of the form')
    print(f'num1 = {0:.{default_float_value}f}')
    print(f'num2 = {0:.{default_float_value}f}')
    print(f'num1 + num2 = \n')
    print(f'{quit_str}')
    num1_input: float = float(input('Enter num1: '))
    print(f'{quit_str}')
    num2_input: float = float(input('Enter num2: '))
    answer = num1_input + num2_input
    saved_items.append(answer)
    print()
    print(f'Success:\nnum1 = {num1_input:.{default_float_value}f}\nnum2 = {num2_input:.{default_float_value}f}')
    print(f'num1 + num2 = {answer:.{default_float_value}f}\n')


def subtraction_arithmetic():
    print(f'Message: Operation is of the form')
    print(f'num1 = {0:.{default_float_value}f}')
    print(f'num2 = {0:.{default_float_value}f}')
    print(f'num1 - num2 = \n')
    print(f'{quit_str}')
    num1_input: float = float(input('Enter num1: '))
    print(f'{quit_str}')
    num2_input: float = float(input('Enter num2: '))
    answer = num1_input - num2_input
    saved_items.append(answer)
    print()
    print(f'Success:\nnum1 = {num1_input:.{default_float_value}f}\nnum2 = {num2_input:.{default_float_value}f}')
    print(f'num1 - num2 = {answer:.{default_float_value}f}\n')

def multiplication_arithmetic():
    print(f'Message: Operation is of the form')
    print(f'num1 = {0:.{default_float_value}f}')
    print(f'num2 = {0:.{default_float_value}f}')
    print(f'num1 * num2 = \n')
    print(f'{quit_str}')
    num1_input: float = float(input('Enter num1: '))
    print(f'{quit_str}')
    num2_input: float = float(input('Enter num2: '))
    answer = num1_input * num2_input
    saved_items.append(answer)
    print()
    print(f'Success:\nnum1 = {num1_input:.{default_float_value}f}\nnum2 = {num2_input:.{default_float_value}f}')
    print(f'num1 * num2 = {answer:.{default_float_value}f}\n')


def division_arithmetic():
    try:
        print(f'Message: Operation is of the form')
        print(f'num1 = {0:.{default_float_value}f}')
        print(f'num2 = {0:.{default_float_value}f}')
        print(f'num1 / num2 = \n')
        print(f'{quit_str}')
        num1_input: float = float(input('Enter num1: '))
        print(f'{quit_str}')
        num2_input: float = float(input('Enter num2: '))
        answer = num1_input / num2_input
        saved_items.append(answer)
        print()
        print(f'Success:\nnum1 = {num1_input:.{default_float_value}f}\nnum2 = {num2_input:.{default_float_value}f}')
        print(f'num1 / num2 = {answer:.{default_float_value}f}\n')

    except ZeroDivisionError:
        print('\nError: Cannot divide by zero\n')

def floor_division_arithmetic():
    try:
        print(f'Message: Operation is of the form')
        print(f'num1 = {0:.{default_float_value}f}')
        print(f'num2 = {0:.{default_float_value}f}')
        print(f'num1 // num2 = \n')
        print(f'{quit_str}')
        num1_input: float = float(input('Enter num1: '))
        print(f'{quit_str}')
        num2_input: float = float(input('Enter num2: '))
        answer = num1_input // num2_input
        saved_items.append(answer)
        print()
        print(f'Success:\nnum1 = {num1_input:.{default_float_value}f}\nnum2 = {num2_input:.{default_float_value}f}')
        print(f'num1 // num2 = {answer:.{default_float_value}f}\n')

    except ZeroDivisionError:
        print('\nError: Cannot divide by zero\n')

def modulus_arithmetic():
    try:
        print(f'Message: Operation is of the form')
        print(f'num1 = {0:.{default_float_value}f}')
        print(f'num2 = {0:.{default_float_value}f}')
        print(f'num1 % num2 = \n')
        print(f'{quit_str}')
        num1_input: float = float(input('Enter num1: '))
        print(f'{quit_str}')
        num2_input: float = float(input('Enter num2: '))
        answer = num1_input % num2_input
        saved_items.append(answer)
        print()
        print(f'Success:\nnum1 = {num1_input:.{default_float_value}f}\nnum2 = {num2_input:.{default_float_value}f}')
        print(f'num1 % num2 = {answer:.{default_float_value}f}\n')

    except ZeroDivisionError:
        print('\nError: Cannot divide by zero\n')

def exponetial_arithmetic():
    print(f'Message: Operation is of the form')
    print(f'num = {0:.{default_float_value}f}')
    print(f'e^num =')
    print(f'\n{quit_str}')
    num_input: float = float(input('Enter num: '))
    answer = math.exp(num_input)
    print()
    print(f'Success:\nnum = {num_input}\ne^num = {answer}\n')
    saved_items.append(answer)
    
def power_arithmetic():
    try:
        print(f'Message: Operation is of the form')
        print(f'base = {0:.{default_float_value}f}')
        print(f'exp = {0:.{default_float_value}f}')
        print(f'base ^ exp = \n')
        print(f'{quit_str}')
        base_input: float = float(input('Enter base: '))
        print(f'{quit_str}')
        exp_input: float = float(input('Enter exp: '))
        answer = math.pow(base_input, exp_input)
        saved_items.append(answer)
        print()
        print(f'Success:\nbase = {base_input:.{default_float_value}f}\nexp = {exp_input:.{default_float_value}f}')
        print(f'base / exp = {answer:.{default_float_value}f}\n')

    except TypeError:
        print('\nError: expected a float but got a string\n')

def logrithm_arithmetic():
    try:
        print(f'Message: Operation is of the form')
        print(f'base = {0:.{default_float_value}f}')
        print(f'num = {0:.{default_float_value}f}')
        print(f'Log_base ^ num = \n')
        print(f'{quit_str}')
        base_input: float = float(input('Enter base: '))
        print(f'{quit_str}')
        exp_input: float = float(input('Enter num: '))
        answer = math.log(exp_input, base_input)
        saved_items.append(answer)
        print()
        print(f'Success:\nbase = {base_input:.{default_float_value}f}\nnum = {exp_input:.{default_float_value}f}')
        print(f'Log_base ^ num = {answer:.{default_float_value}f}\n')

    except TypeError:
        print('\nError: expected a float but got a string!\n')
    
    except ValueError:
        print(f'Error: enter a positive number!')

    except ZeroDivisionError:
        print(f'Error: please enter a value greater than 1')


while running_app:
    print(f'{menu_header}')
    for i in range(len(main_menu)):
        print(f'{i+1}. {main_menu[i]}')
    print(f'{menu_header}\n')
    print(f'{quit_str}')
    menu_select: str = input('Choose a menu: ')
    print()
    if menu_select.isdigit():
        int_menu_select = int(menu_select)
        if int_menu_select == 1:
            run_calculator: bool = True
            while run_calculator:
                print(f'{calculator_header}')
                for i in range(len(calculator_menu)):
                    print(f'{i+1}. {calculator_menu[i]}')
                print(f'{calculator_header}\n')
                print(f'{quit_str}')
                operation_input: str = input('Enter an operation: ')
                if operation_input.isdigit():
                    int_operation_input = int(operation_input)

                    if int_operation_input == 1:
                        if len(saved_items) < 1:
                            try:
                                addition_arithmetic()
                                print(f'{rerun_header}')
                                for i in range(len(rerun_condition)):
                                    print(f'{i+1}. {rerun_condition[i]}')
                                print(f'{rerun_header}\n')
                                print(f'{quit_str}')
                                perform_another_operation_input: str = input('Do you wish to perform another operation: ')
                                if perform_another_operation_input.isdigit():
                                    int_perform_another_operation = int(perform_another_operation_input)
                                    if int_perform_another_operation == 1:
                                        print()
                                        pass
                                    elif int_perform_another_operation == 2:
                                        run_calculator = False
                                        print()
                                    else:
                                        print(f'Error:\nSelection {int_perform_another_operation} is not valid expected 1 - 2')
                                elif perform_another_operation_input in quit_list:
                                    print(f'\n{settings_warning_msg}\n')
                                    run_calculator = False
                            except ValueError:
                                print(f'{string_error_msg}')
                        elif len(saved_items) > 0:
                            try:
                                print(f'Message: Operation is of the form')
                                print(f'num1 = {0:.{default_float_value}f}')
                                print(f'num2 = {0:.{default_float_value}f}')
                                print(f'num1 + num2 = \n')
                                print(f'Message: Previous Result available: {saved_items[-1]:.{default_float_value}f}\n')
                                print(f'{reuse_header}')
                                for i in range(len(rerun_condition)):
                                    print(f'{i+1}. {rerun_condition[i]}')
                                print(f'{reuse_header}\n')
                                print(f'{quit_str}')
                                reuse_input: str = input('Do you want to reuse this result: ')
                                if reuse_input.isdigit():
                                    int_reuse_input = int(reuse_input)
                                    if int_reuse_input == 1:
                                        print(f'\n{select_reuse_header}')
                                        for i in range(len(num_option)):
                                            print(f'{i+1}. {num_option[i]}')
                                        print(f'{select_reuse_header}\n')
                                        print(f'{quit_str}')
                                        try:
                                            select_operand: int = int(input('Select the operand to use: '))
                                            if select_operand == 1:
                                                print(f'\nMessage:\nnum1 = {saved_items[-1]:.{default_float_value}f}\n')
                                                print(f'{quit_str}')
                                                request_num2: float = float(input('Enter num2: '))
                                                new_answer = saved_items[-1] + request_num2
                                                saved_items.append(new_answer)
                                                print()
                                                print(f'Success:\nnum1 = {saved_items[-2]:.{default_float_value}f}\nnum2 = {request_num2:.{default_float_value}f}\nnum1 + num2 = {new_answer:.{default_float_value}f}\n')

                                                print(f'{rerun_header}')
                                                for i in range(len(rerun_condition)):
                                                    print(f'{i+1}. {rerun_condition[i]}')
                                                print(f'{rerun_header}\n')
                                                print(f'{quit_str}')
                                                perform_another_operation_input: str = input('Do you wish to perform another operation: ')
                                                if perform_another_operation_input.isdigit():
                                                    int_perform_another_operation = int(perform_another_operation_input)
                                                    if int_perform_another_operation == 1:
                                                        print()
                                                        pass
                                                    elif int_perform_another_operation == 2:
                                                        run_calculator = False
                                                        print()
                                                    else:
                                                        print(f'Error:\nSelection {int_perform_another_operation} is not valid expected 1 - 2')

                                                elif perform_another_operation_input in quit_list:
                                                    print(f'\n{settings_warning_msg}\n')
                                                    run_calculator = False

                                            elif select_operand == 2:
                                                print(f'\nMessage:\nnum2 = {saved_items[-1]}\n')
                                                print(f'{quit_str}')
                                                request_num2: float = float(input('Enter num1: '))
                                                new_answer = saved_items[-1] + request_num2
                                                saved_items.append(new_answer)
                                                print()
                                                print(f'Success:\nnum1 = {saved_items[-2]:.{default_float_value}f}\nnum2 = {request_num2:.{default_float_value}f}\nnum1 + num2 = {new_answer:.{default_float_value}f}\n')

                                                print(f'{rerun_header}')
                                                for i in range(len(rerun_condition)):
                                                    print(f'{i+1}. {rerun_condition[i]}')
                                                print(f'{rerun_header}\n')
                                                print(f'{quit_str}')
                                                perform_another_operation_input: str = input('Do you wish to perform another operation: ')
                                                if perform_another_operation_input.isdigit():
                                                    int_perform_another_operation = int(perform_another_operation_input)
                                                    if int_perform_another_operation == 1:
                                                        print()
                                                        pass
                                                    elif int_perform_another_operation == 2:
                                                        run_calculator = False
                                                        print()
                                                    else:
                                                        print(f'Error:\nSelection {int_perform_another_operation} is not valid expected 1 - 2')

                                                elif perform_another_operation_input in quit_list:
                                                    print(f'\n{settings_warning_msg}\n')
                                                    run_calculator = False
                                            else:
                                                print(f'Error:\nSelection {select_operand} is not valid expected 1-2')                                                    

                                        except ValueError:
                                            print(f'{string_error_msg}\n')

                                        pass
                                    elif int_reuse_input == 2:
                                        addition_arithmetic()
                                        print(f'{rerun_header}')
                                        for i in range(len(rerun_condition)):
                                            print(f'{i+1}. {rerun_condition[i]}')
                                        print(f'{rerun_header}\n')
                                        print(f'{quit_str}')
                                        perform_another_operation_input: str = input('Do you wish to perform another operation: ')
                                        if perform_another_operation_input.isdigit():
                                            int_perform_another_operation = int(perform_another_operation_input)
                                            if int_perform_another_operation == 1:
                                                print()
                                                pass
                                            elif int_perform_another_operation == 2:
                                                run_calculator = False
                                                print()
                                            else:
                                                print(f'Error:\nSelection {int_perform_another_operation} is not valid expected 1 - 2')        
                                    else:
                                        print(f'Error:\nSelection {int_reuse_input} is not valid expected 1 - 2\n')
                                elif reuse_input in quit_list:
                                    run_calculator = False
                                    print()

                                else:
                                    print(f'{string_error_msg}')
                            except ValueError:
                                print(f'{string_error_msg}')

                    #Subtraction
                    elif int_operation_input == 2:
                        if len(saved_items) < 1:
                            try:
                                subtraction_arithmetic()
                                print(f'{rerun_header}')
                                for i in range(len(rerun_condition)):
                                    print(f'{i+1}. {rerun_condition[i]}')
                                print(f'{rerun_header}\n')
                                print(f'{quit_str}')
                                perform_another_operation_input: str = input('Do you wish to perform another operation: ')
                                if perform_another_operation_input.isdigit():
                                    int_perform_another_operation = int(perform_another_operation_input)
                                    if int_perform_another_operation == 1:
                                        print()
                                        pass

                                    elif int_perform_another_operation == 2:
                                        run_calculator = False
                                        print()
                                    else:
                                        print(f'Error:\nSelection {int_perform_another_operation} is not valid expected 1 - 2')

                                elif perform_another_operation_input in quit_list:
                                    print(f'\n{settings_warning_msg}\n')
                                    run_calculator = False
                            except ValueError:
                                print(f'{string_error_msg}')

                        elif len(saved_items) > 0:
                            try:
                                print(f'Message: Operation is of the form')
                                print(f'num1 = {0:.{default_float_value}f}')
                                print(f'num2 = {0:.{default_float_value}f}')
                                print(f'num1 - num2 = \n')
                                print(f'Message: Previous Result available: {saved_items[-1]:.{default_float_value}f}\n')
                                print(f'{reuse_header}')
                                for i in range(len(rerun_condition)):
                                    print(f'{i+1}. {rerun_condition[i]}')
                                print(f'{reuse_header}\n')
                                print(f'{quit_str}')
                                reuse_input: str = input('Do you want to reuse this result: ')
                                if reuse_input.isdigit():
                                    int_reuse_input = int(reuse_input)
                                    if int_reuse_input == 1:
                                        print(f'\n{select_reuse_header}')
                                        for i in range(len(num_option)):
                                            print(f'{i+1}. {num_option[i]}')
                                        print(f'{select_reuse_header}\n')
                                        print(f'{quit_str}')
                                        try:
                                            select_operand: int = int(input('Select the operand to use: '))
                                            if select_operand == 1:
                                                print(f'\nMessage:\nnum1 = {saved_items[-1]:.{default_float_value}f}\n')
                                                print(f'{quit_str}')
                                                request_num2: float = float(input('Enter num2: '))
                                                new_answer = saved_items[-1] - request_num2
                                                saved_items.append(new_answer)
                                                print()
                                                print(f'Success:\nnum1 = {saved_items[-2]:.{default_float_value}f}\nnum2 = {request_num2:.{default_float_value}f}\nnum1 - num2 = {new_answer:.{default_float_value}f}\n')

                                                print(f'{rerun_header}')
                                                for i in range(len(rerun_condition)):
                                                    print(f'{i+1}. {rerun_condition[i]}')
                                                print(f'{rerun_header}\n')
                                                print(f'{quit_str}')
                                                perform_another_operation_input: str = input('Do you wish to perform another operation: ')
                                                if perform_another_operation_input.isdigit():
                                                    int_perform_another_operation = int(perform_another_operation_input)
                                                    if int_perform_another_operation == 1:
                                                        print()
                                                        pass
                                                    elif int_perform_another_operation == 2:
                                                        run_calculator = False
                                                        print()
                                                    else:
                                                        print(f'Error:\nSelection {int_perform_another_operation} is not valid expected 1 - 2')

                                                elif perform_another_operation_input in quit_list:
                                                    print(f'\n{settings_warning_msg}\n')
                                                    run_calculator = False

                                            elif select_operand == 2:
                                                print(f'\nMessage:\nnum2 = {saved_items[-1]:.{default_float_value}f}\n')
                                                print(f'{quit_str}')
                                                request_num2: float = float(input('Enter num1: '))
                                                new_answer = saved_items[-1] - request_num2
                                                saved_items.append(new_answer)
                                                print()
                                                print(f'Success:\nnum1 = {saved_items[-2]:.{default_float_value}f}\nnum2 = {request_num2:.{default_float_value}f}\nnum1 - num2 = {new_answer:.{default_float_value}f}\n')

                                                print(f'{rerun_header}')
                                                for i in range(len(rerun_condition)):
                                                    print(f'{i+1}. {rerun_condition[i]}')
                                                print(f'{rerun_header}\n')
                                                print(f'{quit_str}')
                                                perform_another_operation_input: str = input('Do you wish to perform another operation: ')
                                                if perform_another_operation_input.isdigit():
                                                    int_perform_another_operation = int(perform_another_operation_input)
                                                    if int_perform_another_operation == 1:
                                                        print()
                                                        pass
                                                    elif int_perform_another_operation == 2:
                                                        run_calculator = False
                                                        print()
                                                    else:
                                                        print(f'Error:\nSelection {int_perform_another_operation} is not valid expected 1 - 2')

                                                elif perform_another_operation_input in quit_list:
                                                    print(f'\n{settings_warning_msg}\n')
                                                    run_calculator = False
                                            else:
                                                print(f'Error:\nSelection {select_operand} is not valid expected 1-2')                                                    

                                        except ValueError:
                                            print(f'{string_error_msg}\n')

                                    elif int_reuse_input == 2:
                                        subtraction_arithmetic()
                                        print(f'{rerun_header}')
                                        for i in range(len(rerun_condition)):
                                            print(f'{i+1}. {rerun_condition[i]}')
                                        print(f'{rerun_header}\n')
                                        print(f'{quit_str}')
                                        perform_another_operation_input: str = input('Do you wish to perform another operation: ')
                                        if perform_another_operation_input.isdigit():
                                            int_perform_another_operation = int(perform_another_operation_input)
                                            if int_perform_another_operation == 1:
                                                print()
                                                pass
                                            elif int_perform_another_operation == 2:
                                                run_calculator = False
                                                print()
                                            else:
                                                print(f'Error:\nSelection {int_perform_another_operation} is not valid expected 1 - 2')
                                                                                
                                    else:
                                        print(f'Error:\nSelection {int_reuse_input} is not valid expected 1 - 2\n')

                                elif reuse_input in quit_list:
                                    run_calculator = False
                                    print()

                                else:
                                    print(f'{string_error_msg}')                                
                            except ValueError:
                                print(f'{string_error_msg}')

                    #Multiplication
                    elif int_operation_input == 3:
                        if len(saved_items) < 1:
                            try:
                                multiplication_arithmetic()
                                print(f'{rerun_header}')
                                for i in range(len(rerun_condition)):
                                    print(f'{i+1}. {rerun_condition[i]}')
                                print(f'{rerun_header}\n')
                                print(f'{quit_str}')
                                perform_another_operation_input: str = input('Do you wish to perform another operation: ')
                                if perform_another_operation_input.isdigit():
                                    int_perform_another_operation = int(perform_another_operation_input)
                                    if int_perform_another_operation == 1:
                                        print()
                                        pass

                                    elif int_perform_another_operation == 2:
                                        run_calculator = False
                                        print()
                                    else:
                                        print(f'Error:\nSelection {int_perform_another_operation} is not valid expected 1 - 2')

                                elif perform_another_operation_input in quit_list:
                                    print(f'\n{settings_warning_msg}\n')
                                    run_calculator = False

                            except ValueError:
                                print(f'{string_error_msg}')

                        elif len(saved_items) > 0:
                            ##################################################
                            try:
                                print(f'Message: Operation is of the form')
                                print(f'num1 = {0:.{default_float_value}f}')
                                print(f'num2 = {0:.{default_float_value}f}')
                                print(f'num1 - num2 = \n')
                                print(f'Message: Previous Result available: {saved_items[-1]:.{default_float_value}f}\n')
                                print(f'{reuse_header}')
                                for i in range(len(rerun_condition)):
                                    print(f'{i+1}. {rerun_condition[i]}')
                                print(f'{reuse_header}\n')
                                print(f'{quit_str}')
                                reuse_input: str = input('Do you want to reuse this result: ')
                                if reuse_input.isdigit():
                                    int_reuse_input = int(reuse_input)
                                    if int_reuse_input == 1:
                                        print(f'\n{select_reuse_header}')
                                        for i in range(len(num_option)):
                                            print(f'{i+1}. {num_option[i]}')
                                        print(f'{select_reuse_header}\n')
                                        print(f'{quit_str}')
                                        try:
                                            select_operand: int = int(input('Select the operand to use: '))
                                            if select_operand == 1:
                                                print(f'\nMessage:\nnum1 = {saved_items[-1]:.{default_float_value}f}\n')
                                                print(f'{quit_str}')
                                                request_num2: float = float(input('Enter num2: '))
                                                new_answer = saved_items[-1] * request_num2
                                                saved_items.append(new_answer)
                                                print()
                                                print(f'Success:\nnum1 = {saved_items[-2]:.{default_float_value}f}\nnum2 = {request_num2:.{default_float_value}f}\nnum1 * num2 = {new_answer:.{default_float_value}f}\n')

                                                print(f'{rerun_header}')
                                                for i in range(len(rerun_condition)):
                                                    print(f'{i+1}. {rerun_condition[i]}')
                                                print(f'{rerun_header}\n')
                                                print(f'{quit_str}')
                                                perform_another_operation_input: str = input('Do you wish to perform another operation: ')
                                                if perform_another_operation_input.isdigit():
                                                    int_perform_another_operation = int(perform_another_operation_input)
                                                    if int_perform_another_operation == 1:
                                                        print()
                                                        pass
                                                    elif int_perform_another_operation == 2:
                                                        run_calculator = False
                                                        print()
                                                    else:
                                                        print(f'Error:\nSelection {int_perform_another_operation} is not valid expected 1 - 2')

                                                elif perform_another_operation_input in quit_list:
                                                    print(f'\n{settings_warning_msg}\n')
                                                    run_calculator = False

                                            elif select_operand == 2:
                                                print(f'\nMessage:\nnum2 = {saved_items[-1]:.{default_float_value}f}\n')
                                                print(f'{quit_str}')
                                                request_num2: float = float(input('Enter num1: '))
                                                new_answer = saved_items[-1] * request_num2
                                                saved_items.append(new_answer)
                                                print()
                                                print(f'Success:\nnum1 = {saved_items[-2]:.{default_float_value}f}\nnum2 = {request_num2:.{default_float_value}f}\nnum1 * num2 = {new_answer:.{default_float_value}f}\n')

                                                print(f'{rerun_header}')
                                                for i in range(len(rerun_condition)):
                                                    print(f'{i+1}. {rerun_condition[i]}')
                                                print(f'{rerun_header}\n')
                                                print(f'{quit_str}')
                                                perform_another_operation_input: str = input('Do you wish to perform another operation: ')
                                                if perform_another_operation_input.isdigit():
                                                    int_perform_another_operation = int(perform_another_operation_input)
                                                    if int_perform_another_operation == 1:
                                                        print()
                                                        pass
                                                    elif int_perform_another_operation == 2:
                                                        run_calculator = False
                                                        print()
                                                    else:
                                                        print(f'Error:\nSelection {int_perform_another_operation} is not valid expected 1 - 2')

                                                elif perform_another_operation_input in quit_list:
                                                    print(f'\n{settings_warning_msg}\n')
                                                    run_calculator = False
                                            else:
                                                print(f'Error:\nSelection {select_operand} is not valid expected 1-2')                                                    

                                        except ValueError:
                                            print(f'{string_error_msg}\n')

                                    elif int_reuse_input == 2:
                                        multiplication_arithmetic()
                                        print(f'{rerun_header}')
                                        for i in range(len(rerun_condition)):
                                            print(f'{i+1}. {rerun_condition[i]}')
                                        print(f'{rerun_header}\n')
                                        print(f'{quit_str}')
                                        perform_another_operation_input: str = input('Do you wish to perform another operation: ')
                                        if perform_another_operation_input.isdigit():
                                            int_perform_another_operation = int(perform_another_operation_input)
                                            if int_perform_another_operation == 1:
                                                print()
                                                pass
                                            elif int_perform_another_operation == 2:
                                                run_calculator = False
                                                print()
                                            else:
                                                print(f'Error:\nSelection {int_perform_another_operation} is not valid expected 1 - 2')
                                                                                
                                    else:
                                        print(f'Error:\nSelection {int_reuse_input} is not valid expected 1 - 2\n')

                                elif reuse_input in quit_list:
                                    run_calculator = False
                                    print()

                                else:
                                    print(f'{string_error_msg}')                                
                            except ValueError:
                                print(f'{string_error_msg}')


                    #Division
                    elif int_operation_input == 4:
                        if len(saved_items) < 1:
                            try:
                                division_arithmetic()
                                print(f'{rerun_header}')
                                for i in range(len(rerun_condition)):
                                    print(f'{i+1}. {rerun_condition[i]}')
                                print(f'{rerun_header}\n')
                                print(f'{quit_str}')
                                perform_another_operation_input: str = input('Do you wish to perform another operation: ')
                                if perform_another_operation_input.isdigit():
                                    int_perform_another_operation = int(perform_another_operation_input)
                                    if int_perform_another_operation == 1:
                                        print()
                                        pass

                                    elif int_perform_another_operation == 2:
                                        run_calculator = False
                                        print()
                                    else:
                                        print(f'Error:\nSelection {int_perform_another_operation} is not valid expected 1 - 2')

                                elif perform_another_operation_input in quit_list:
                                    print(f'\n{settings_warning_msg}\n')
                                    run_calculator = False

                            except ValueError:
                                print(f'{string_error_msg}')

                        elif len(saved_items) > 0:
                            try:
                                print(f'Message: Operation is of the form')
                                print(f'num1 = {0:.{default_float_value}f}')
                                print(f'num2 = {0:.{default_float_value}f}')
                                print(f'num1 / num2 = \n')

                                print(f'Message: Previous Result available: {saved_items[-1]:.{default_float_value}f}\n')
                                print(f'{reuse_header}')
                                for i in range(len(rerun_condition)):
                                    print(f'{i+1}. {rerun_condition[i]}')
                                print(f'{reuse_header}\n')
                                print(f'{quit_str}')
                                reuse_input: str = input('Do you want to reuse this result: ')
                                if reuse_input.isdigit():
                                    int_reuse_input = int(reuse_input)
                                    if int_reuse_input == 1:

                                        try:
                                            print(f'\n{select_reuse_header}')
                                            for i in range(len(num_option)):
                                                print(f'{i+1}. {num_option[i]}')
                                            print(f'{select_reuse_header}\n')
                                            print(f'{quit_str}')
                                            try:
                                                select_operand: int = int(input('Select the operand to use: '))
                                                if select_operand == 1:
                                                    print(f'\nMessage:\nnum1 = {saved_items[-1]:.{default_float_value}f}\n')
                                                    print(f'{quit_str}')
                                                    request_num2: float = float(input('Enter num2: '))
                                                    new_answer = saved_items[-1] / request_num2
                                                    saved_items.append(new_answer)
                                                    print()
                                                    print(f'Success:\nnum1 = {saved_items[-2]:.{default_float_value}f}\nnum2 = {request_num2:.{default_float_value}f}\nnum1 / num2 = {new_answer:.{default_float_value}f}\n')

                                                    print(f'{rerun_header}')
                                                    for i in range(len(rerun_condition)):
                                                        print(f'{i+1}. {rerun_condition[i]}')
                                                    print(f'{rerun_header}\n')
                                                    print(f'{quit_str}')
                                                    perform_another_operation_input: str = input('Do you wish to perform another operation: ')
                                                    if perform_another_operation_input.isdigit():
                                                        int_perform_another_operation = int(perform_another_operation_input)
                                                        if int_perform_another_operation == 1:
                                                            print()
                                                            pass
                                                        elif int_perform_another_operation == 2:
                                                            run_calculator = False
                                                            print()
                                                        else:
                                                            print(f'Error:\nSelection {int_perform_another_operation} is not valid expected 1 - 2')

                                                    elif perform_another_operation_input in quit_list:
                                                        print(f'\n{settings_warning_msg}\n')
                                                        run_calculator = False

                                                elif select_operand == 2:
                                                    print(f'\nMessage:\nnum2 = {saved_items[-1]:.{default_float_value}f}\n')
                                                    print(f'{quit_str}')
                                                    request_num2: float = float(input('Enter num1: '))
                                                    new_answer = saved_items[-1] / request_num2
                                                    saved_items.append(new_answer)
                                                    print()
                                                    print(f'Success:\nnum1 = {saved_items[-2]:.{default_float_value}f}\nnum2 = {request_num2:.{default_float_value}f}\nnum1 / num2 = {new_answer:.{default_float_value}f}\n')

                                                    print(f'{rerun_header}')
                                                    for i in range(len(rerun_condition)):
                                                        print(f'{i+1}. {rerun_condition[i]}')
                                                    print(f'{rerun_header}\n')
                                                    print(f'{quit_str}')
                                                    perform_another_operation_input: str = input('Do you wish to perform another operation: ')
                                                    if perform_another_operation_input.isdigit():
                                                        int_perform_another_operation = int(perform_another_operation_input)
                                                        if int_perform_another_operation == 1:
                                                            print()
                                                            pass
                                                        elif int_perform_another_operation == 2:
                                                            run_calculator = False
                                                            print()
                                                        else:
                                                            print(f'Error:\nSelection {int_perform_another_operation} is not valid expected 1 - 2')

                                                    elif perform_another_operation_input in quit_list:
                                                        print(f'\n{settings_warning_msg}\n')
                                                        run_calculator = False

                                                else:
                                                    print(f'Error:\nSelection {select_operand} is not valid expected 1-2')                                                    

                                            except ValueError:
                                                print(f'{string_error_msg}\n')

                                            pass

                                        except ZeroDivisionError:
                                            print(f'\nError: Cannot divide by zero!\n')
                                
                                    elif int_reuse_input == 2:
                                        division_arithmetic()
                                        print(f'{rerun_header}')
                                        for i in range(len(rerun_condition)):
                                            print(f'{i+1}. {rerun_condition[i]}')
                                        print(f'{rerun_header}\n')
                                        print(f'{quit_str}')
                                        perform_another_operation_input: str = input('Do you wish to perform another operation: ')
                                        if perform_another_operation_input.isdigit():
                                            int_perform_another_operation = int(perform_another_operation_input)
                                            if int_perform_another_operation == 1:
                                                print()
                                                pass
                                            elif int_perform_another_operation == 2:
                                                run_calculator = False
                                                print()
                                            else:
                                                print(f'Error:\nSelection {int_perform_another_operation} is not valid expected 1 - 2')
                                    else:
                                        print(f'Error:\nSelection {int_reuse_input} is not valid expected 1 - 2\n')

                                elif reuse_input in quit_list:
                                    run_calculator = False
                                    print()

                                else:
                                    print(f'{string_error_msg}')                                
                            except ValueError:
                                print(f'{string_error_msg}')


                    #Floor Division
                    elif int_operation_input == 5:
                        if len(saved_items) < 1:
                            try:
                                floor_division_arithmetic()
                                print(f'{rerun_header}')
                                for i in range(len(rerun_condition)):
                                    print(f'{i+1}. {rerun_condition[i]}')
                                print(f'{rerun_header}\n')
                                print(f'{quit_str}')
                                perform_another_operation_input: str = input('Do you wish to perform another operation: ')
                                if perform_another_operation_input.isdigit():
                                    int_perform_another_operation = int(perform_another_operation_input)
                                    if int_perform_another_operation == 1:
                                        print()
                                        pass

                                    elif int_perform_another_operation == 2:
                                        run_calculator = False
                                        print()
                                    else:
                                        print(f'Error:\nSelection {int_perform_another_operation} is not valid expected 1 - 2')

                                elif perform_another_operation_input in quit_list:
                                    print(f'\n{settings_warning_msg}\n')
                                    run_calculator = False

                            except ValueError:
                                print(f'{string_error_msg}')

                        elif len(saved_items) > 0:
                            try:
                                print(f'Message: Operation is of the form')
                                print(f'num1 = {0:.{default_float_value}f}')
                                print(f'num2 = {0:.{default_float_value}f}')
                                print(f'num1 // num2 = \n')

                                print(f'Message: Previous Result available: {saved_items[-1]:.{default_float_value}f}\n')
                                print(f'{reuse_header}')
                                for i in range(len(rerun_condition)):
                                    print(f'{i+1}. {rerun_condition[i]}')
                                print(f'{reuse_header}\n')
                                print(f'{quit_str}')
                                reuse_input: str = input('Do you want to reuse this result: ')
                                if reuse_input.isdigit():
                                    int_reuse_input = int(reuse_input)
                                    if int_reuse_input == 1:
  
                                        try:
                                            print(f'\n{select_reuse_header}')
                                            for i in range(len(num_option)):
                                                print(f'{i+1}. {num_option[i]}')
                                            print(f'{select_reuse_header}\n')
                                            print(f'{quit_str}')
                                            try:
                                                select_operand: int = int(input('Select the operand to use: '))
                                                if select_operand == 1:
                                                    print(f'\nMessage:\nnum1 = {saved_items[-1]}\n')
                                                    print(f'{quit_str}')
                                                    request_num2: float = float(input('Enter num2: '))
                                                    new_answer = saved_items[-1] // request_num2
                                                    saved_items.append(new_answer)
                                                    print()
                                                    print(f'Success:\nnum1 = {saved_items[-2]:.{default_float_value}f}\nnum2 = {request_num2:.{default_float_value}f}\nnum1 // num2 = {new_answer:.{default_float_value}f}\n')

                                                    print(f'{rerun_header}')
                                                    for i in range(len(rerun_condition)):
                                                        print(f'{i+1}. {rerun_condition[i]}')
                                                    print(f'{rerun_header}\n')
                                                    print(f'{quit_str}')
                                                    perform_another_operation_input: str = input('Do you wish to perform another operation: ')
                                                    if perform_another_operation_input.isdigit():
                                                        int_perform_another_operation = int(perform_another_operation_input)
                                                        if int_perform_another_operation == 1:
                                                            print()
                                                            pass
                                                        elif int_perform_another_operation == 2:
                                                            run_calculator = False
                                                            print()
                                                        else:
                                                            print(f'Error:\nSelection {int_perform_another_operation} is not valid expected 1 - 2')

                                                    elif perform_another_operation_input in quit_list:
                                                        print(f'\n{settings_warning_msg}\n')
                                                        run_calculator = False

                                                elif select_operand == 2:
                                                    print(f'\nMessage:\nnum2 = {saved_items[-1]:.{default_float_value}f}\n')
                                                    print(f'{quit_str}')
                                                    request_num2: float = float(input('Enter num1: '))
                                                    new_answer = saved_items[-1] // request_num2
                                                    saved_items.append(new_answer)
                                                    print()
                                                    print(f'Success:\nnum1 = {saved_items[-2]:.{default_float_value}f}\nnum2 = {request_num2:.{default_float_value}f}\nnum1 // num2 = {new_answer:.{default_float_value}f}\n')

                                                    print(f'{rerun_header}')
                                                    for i in range(len(rerun_condition)):
                                                        print(f'{i+1}. {rerun_condition[i]}')
                                                    print(f'{rerun_header}\n')
                                                    print(f'{quit_str}')
                                                    perform_another_operation_input: str = input('Do you wish to perform another operation: ')
                                                    if perform_another_operation_input.isdigit():
                                                        int_perform_another_operation = int(perform_another_operation_input)
                                                        if int_perform_another_operation == 1:
                                                            print()
                                                            pass
                                                        elif int_perform_another_operation == 2:
                                                            run_calculator = False
                                                            print()
                                                        else:
                                                            print(f'Error:\nSelection {int_perform_another_operation} is not valid expected 1 - 2')

                                                    elif perform_another_operation_input in quit_list:
                                                        print(f'\n{settings_warning_msg}\n')
                                                        run_calculator = False

                                                else:
                                                    print(f'Error:\nSelection {select_operand} is not valid expected 1-2')                                                    

                                            except ValueError:
                                                print(f'{string_error_msg}\n')

                                        except ZeroDivisionError:
                                            print(f'\nError: Cannot perform floor division with 0!\n')


                                    elif int_reuse_input == 2:
                                        floor_division_arithmetic()
                                        print(f'{rerun_header}')
                                        for i in range(len(rerun_condition)):
                                            print(f'{i+1}. {rerun_condition[i]}')
                                        print(f'{rerun_header}\n')
                                        print(f'{quit_str}')
                                        perform_another_operation_input: str = input('Do you wish to perform another operation: ')
                                        if perform_another_operation_input.isdigit():
                                            int_perform_another_operation = int(perform_another_operation_input)
                                            if int_perform_another_operation == 1:
                                                print()
                                                pass
                                            elif int_perform_another_operation == 2:
                                                run_calculator = False
                                                print()
                                            else:
                                                print(f'Error:\nSelection {int_perform_another_operation} is not valid expected 1 - 2')                  
                                    else:
                                        print(f'Error:\nSelection {int_reuse_input} is not valid expected 1 - 2\n')

                                elif reuse_input in quit_list:
                                    run_calculator = False
                                    print()

                                else:
                                    print(f'{string_error_msg}')                                
                            except ValueError:
                                print(f'{string_error_msg}')


                    #Modulus
                    elif int_operation_input == 6:
                        if len(saved_items) < 1:
                            try:
                                modulus_arithmetic()
                                print(f'{rerun_header}')
                                for i in range(len(rerun_condition)):
                                    print(f'{i+1}. {rerun_condition[i]}')
                                print(f'{rerun_header}\n')
                                print(f'{quit_str}')
                                perform_another_operation_input: str = input('Do you wish to perform another operation: ')
                                if perform_another_operation_input.isdigit():
                                    int_perform_another_operation = int(perform_another_operation_input)
                                    if int_perform_another_operation == 1:
                                        print()
                                        pass

                                    elif int_perform_another_operation == 2:
                                        run_calculator = False
                                        print()
                                    else:
                                        print(f'Error:\nSelection {int_perform_another_operation} is not valid expected 1 - 2')

                                elif perform_another_operation_input in quit_list:
                                    print(f'\n{settings_warning_msg}\n')
                                    run_calculator = False

                            except ValueError:
                                print(f'{string_error_msg}')

                        elif len(saved_items) > 0:
                            try:
                                print(f'Message: Operation is of the form')
                                print(f'num1 = {0:.{default_float_value}f}')
                                print(f'num2 = {0:.{default_float_value}f}')
                                print(f'num1 % num2 = \n')
                                print(f'Message: Previous Result available: {saved_items[-1]:.{default_float_value}f}\n')
                                print(f'{reuse_header}')
                                for i in range(len(rerun_condition)):
                                    print(f'{i+1}. {rerun_condition[i]}')
                                print(f'{reuse_header}\n')
                                print(f'{quit_str}')
                                reuse_input: str = input('Do you want to reuse this result: ')
                                if reuse_input.isdigit():
                                    int_reuse_input = int(reuse_input)
                                    if int_reuse_input == 1:
                                        try:
                                            print(f'\n{select_reuse_header}')
                                            for i in range(len(num_option)):
                                                print(f'{i+1}. {num_option[i]}')
                                            print(f'{select_reuse_header}\n')
                                            print(f'{quit_str}')
                                            try:
                                                select_operand: int = int(input('Select the operand to use: '))
                                                if select_operand == 1:
                                                    print(f'\nMessage:\nnum1 = {saved_items[-1]:.{default_float_value}f}\n')
                                                    print(f'{quit_str}')
                                                    request_num2: float = float(input('Enter num2: '))
                                                    new_answer = saved_items[-1] % request_num2
                                                    saved_items.append(new_answer)
                                                    print()
                                                    print(f'Success:\nnum1 = {saved_items[-2]:.{default_float_value}f}\nnum2 = {request_num2:.{default_float_value}f}\nnum1 % num2 = {new_answer:.{default_float_value}f}\n')

                                                    print(f'{rerun_header}')
                                                    for i in range(len(rerun_condition)):
                                                        print(f'{i+1}. {rerun_condition[i]}')
                                                    print(f'{rerun_header}\n')
                                                    print(f'{quit_str}')
                                                    perform_another_operation_input: str = input('Do you wish to perform another operation: ')
                                                    if perform_another_operation_input.isdigit():
                                                        int_perform_another_operation = int(perform_another_operation_input)
                                                        if int_perform_another_operation == 1:
                                                            print()
                                                            pass
                                                        elif int_perform_another_operation == 2:
                                                            run_calculator = False
                                                            print()
                                                        else:
                                                            print(f'Error:\nSelection {int_perform_another_operation} is not valid expected 1 - 2')

                                                    elif perform_another_operation_input in quit_list:
                                                        print(f'\n{settings_warning_msg}\n')
                                                        run_calculator = False

                                                elif select_operand == 2:
                                                    print(f'\nMessage:\nnum2 = {saved_items[-1]:.{default_float_value}f}\n')
                                                    print(f'{quit_str}')
                                                    request_num2: float = float(input('Enter num1: '))
                                                    new_answer = saved_items[-1] % request_num2
                                                    saved_items.append(new_answer)
                                                    print()
                                                    print(f'Success:\nnum1 = {saved_items[-2]:.{default_float_value}f}\nnum2 = {request_num2:.{default_float_value}f}\nnum1 % num2 = {new_answer:.{default_float_value}f}\n')

                                                    print(f'{rerun_header}')
                                                    for i in range(len(rerun_condition)):
                                                        print(f'{i+1}. {rerun_condition[i]}')
                                                    print(f'{rerun_header}\n')
                                                    print(f'{quit_str}')
                                                    perform_another_operation_input: str = input('Do you wish to perform another operation: ')
                                                    if perform_another_operation_input.isdigit():
                                                        int_perform_another_operation = int(perform_another_operation_input)
                                                        if int_perform_another_operation == 1:
                                                            print()
                                                            pass
                                                        elif int_perform_another_operation == 2:
                                                            run_calculator = False
                                                            print()
                                                        else:
                                                            print(f'Error:\nSelection {int_perform_another_operation} is not valid expected 1 - 2')

                                                    elif perform_another_operation_input in quit_list:
                                                        print(f'\n{settings_warning_msg}\n')
                                                        run_calculator = False

                                                else:
                                                    print(f'Error:\nSelection {select_operand} is not valid expected 1-2')                                                    

                                            except ValueError:
                                                print(f'{string_error_msg}\n')

                                                pass
                                        except ZeroDivisionError:
                                            print(f'\nError: Cannot perform modulus operation with 0!\n')

                                        pass

                                    elif int_reuse_input == 2:
                                        modulus_arithmetic()
                                        print(f'{rerun_header}')
                                        for i in range(len(rerun_condition)):
                                            print(f'{i+1}. {rerun_condition[i]}')
                                        print(f'{rerun_header}\n')
                                        print(f'{quit_str}')
                                        perform_another_operation_input: str = input('Do you wish to perform another operation: ')
                                        if perform_another_operation_input.isdigit():
                                            int_perform_another_operation = int(perform_another_operation_input)
                                            if int_perform_another_operation == 1:
                                                print()
                                                pass
                                            elif int_perform_another_operation == 2:
                                                run_calculator = False
                                                print()
                                            else:
                                                print(f'Error:\nSelection {int_perform_another_operation} is not valid expected 1 - 2')                      
                                    else:
                                        print(f'Error:\nSelection {int_reuse_input} is not valid expected 1 - 2\n')

                                elif reuse_input in quit_list:
                                    run_calculator = False
                                    print()

                                else:
                                    print(f'{string_error_msg}')                                
                            except ValueError:
                                print(f'{string_error_msg}')

                    #Exponetial
                    elif int_operation_input == 7:
                        if len(saved_items) < 1:
                            try:
                                exponetial_arithmetic()
                                print(f'{rerun_header}')
                                for i in range(len(rerun_condition)):
                                    print(f'{i+1}. {rerun_condition[i]}')
                                print(f'{rerun_header}\n')
                                print(f'{quit_str}')
                                perform_another_operation_input: str = input('Do you wish to perform another operation: ')
                                if perform_another_operation_input.isdigit():
                                    int_perform_another_operation = int(perform_another_operation_input)
                                    if int_perform_another_operation == 1:
                                        print()
                                        pass

                                    elif int_perform_another_operation == 2:
                                        run_calculator = False
                                        print()
                                    else:
                                        print(f'Error:\nSelection {int_perform_another_operation} is not valid expected 1 - 2')

                                elif perform_another_operation_input in quit_list:
                                    print(f'\n{settings_warning_msg}\n')
                                    run_calculator = False

                            except ValueError:
                                print(f'{string_error_msg}')

                        elif len(saved_items) > 0:
                            try:
                                print(f'Message: Operation is of the form')
                                print(f'num = {0:.{default_float_value}f}')
                                print(f'e^num = \n')
                                print(f'Message: Previous Result available: {saved_items[-1]:.{default_float_value}f}\n')
                                print(f'{reuse_header}')
                                for i in range(len(rerun_condition)):
                                    print(f'{i+1}. {rerun_condition[i]}')
                                print(f'{reuse_header}\n')
                                print(f'{quit_str}')
                                reuse_input: str = input('Do you want to reuse this result: ')
                                if reuse_input.isdigit():
                                    int_reuse_input = int(reuse_input)
                                    try:
                                        if int_reuse_input == 1:
                                            answer = math.exp(saved_items[-1])
                                            saved_items.append(answer)
                                            print(f'Sucess:\nnum = {saved_items[-2]:.{default_float_value}f}\ne^num = {answer:.{default_float_value}f}')
                                            print(f'{rerun_header}')
                                            for i in range(len(rerun_condition)):
                                                print(f'{i+1}. {rerun_condition[i]}')
                                            print(f'{rerun_header}\n')
                                            print(f'{quit_str}')
                                            perform_another_operation_input: str = input('Do you wish to perform another operation: ')
                                            if perform_another_operation_input.isdigit():
                                                int_perform_another_operation = int(perform_another_operation_input)
                                                if int_perform_another_operation == 1:
                                                    print()
                                                    pass
                                                elif int_perform_another_operation == 2:
                                                    run_calculator = False
                                                    print()
                                                else:
                                                    print(f'Error:\nSelection {int_perform_another_operation} is not valid expected 1 - 2')

                                            elif perform_another_operation_input in quit_list:
                                                print(f'\n{settings_warning_msg}\n')
                                                run_calculator = False

                                        elif int_reuse_input == 2:
                                            exponetial_arithmetic()
                                            print(f'{rerun_header}')
                                            for i in range(len(rerun_condition)):
                                                print(f'{i+1}. {rerun_condition[i]}')
                                            print(f'{rerun_header}\n')
                                            print(f'{quit_str}')
                                            perform_another_operation_input: str = input('Do you wish to perform another operation: ')
                                            if perform_another_operation_input.isdigit():
                                                int_perform_another_operation = int(perform_another_operation_input)
                                                if int_perform_another_operation == 1:
                                                    print()
                                                    pass
                                                elif int_perform_another_operation == 2:
                                                    run_calculator = False
                                                    print()
                                                else:
                                                    print(f'Error:\nSelection {int_perform_another_operation} is not valid expected 1 - 2')
                                                                                
                                        else:
                                            print(f'Error:\nSelection {int_reuse_input} is not valid expected 1 - 2\n')

                                    except OverflowError:
                                        print(f'\nError: The calculation you are trying to do has over flown!\nUse Proper value!!!\n')

                                elif reuse_input in quit_list:
                                    run_calculator = False
                                    print()

                                else:
                                    print(f'{string_error_msg}')                                
                            except ValueError:
                                print(f'{string_error_msg}')


                    #Power
                    elif int_operation_input == 8:
                        if len(saved_items) < 1:
                            #Power Arithmetic
                            
                            try:
                                power_arithmetic()
                                print(f'{rerun_header}')
                                for i in range(len(rerun_condition)):
                                    print(f'{i+1}. {rerun_condition[i]}')
                                print(f'{rerun_header}\n')
                                print(f'{quit_str}')
                                perform_another_operation_input: str = input('Do you wish to perform another operation: ')
                                if perform_another_operation_input.isdigit():
                                    int_perform_another_operation = int(perform_another_operation_input)
                                    if int_perform_another_operation == 1:
                                        print()
                                        pass

                                    elif int_perform_another_operation == 2:
                                        run_calculator = False
                                        print()
                                    else:
                                        print(f'Error:\nSelection {int_perform_another_operation} is not valid expected 1 - 2')

                                elif perform_another_operation_input in quit_list:
                                    print(f'\n{settings_warning_msg}\n')
                                    run_calculator = False

                            except ValueError:
                                print(f'{string_error_msg}')

                        elif len(saved_items) > 0:
                            try:
                                print(f'Message: Operation is of the form')
                                print(f'base = {0:.{default_float_value}f}')
                                print(f'exp = {0:.{default_float_value}f}')
                                print(f'base ^ exp = \n')

                                print(f'Message: Previous Result available: {saved_items[-1]:.{default_float_value}f}\n')
                                print(f'{reuse_header}')
                                for i in range(len(rerun_condition)):
                                    print(f'{i+1}. {rerun_condition[i]}')
                                print(f'{reuse_header}\n')
                                print(f'{quit_str}')
                                reuse_input: str = input('Do you want to reuse this result: ')
                                if reuse_input.isdigit():
                                    int_reuse_input = int(reuse_input)
                                    if int_reuse_input == 1:
                                        
                                        print(f'\n{select_reuse_header}')
                                        for i in range(len(pow_list)):
                                            print(f'{i+1}. {pow_list[i]}')
                                        print(f'{select_reuse_header}\n')
                                        print(f'{quit_str}')
                                        try:
                                            select_operand: int = int(input('Select the operand to use: '))
                                            if select_operand == 1:
                                                print(f'\nMessage:\nbase = {saved_items[-1]:.{default_float_value}f}\n')
                                                print(f'{quit_str}')
                                                request_num2: float = float(input('Enter exp: '))
                                                new_answer = math.pow(saved_items[-1], request_num2)
                                                saved_items.append(new_answer)
                                                print()
                                                print(f'Success:\nbase = {saved_items[-2]:.{default_float_value}f}\nexp = {request_num2:.{default_float_value}f}\nbase ^ exp = {new_answer:.{default_float_value}f}\n')

                                                print(f'{rerun_header}')
                                                for i in range(len(rerun_condition)):
                                                    print(f'{i+1}. {rerun_condition[i]}')
                                                print(f'{rerun_header}\n')
                                                print(f'{quit_str}')
                                                perform_another_operation_input: str = input('Do you wish to perform another operation: ')
                                                if perform_another_operation_input.isdigit():
                                                    int_perform_another_operation = int(perform_another_operation_input)
                                                    if int_perform_another_operation == 1:
                                                        print()
                                                        pass
                                                    elif int_perform_another_operation == 2:
                                                        run_calculator = False
                                                        print()
                                                    else:
                                                        print(f'Error:\nSelection {int_perform_another_operation} is not valid expected 1 - 2')

                                                elif perform_another_operation_input in quit_list:
                                                    print(f'\n{settings_warning_msg}\n')
                                                    run_calculator = False

                                            elif select_operand == 2:
                                                print(f'\nMessage:\nexp = {saved_items[-1]:.{default_float_value}f}\n')
                                                print(f'{quit_str}')
                                                request_num2: float = float(input('Enter base: '))
                                                new_answer = math.pow(saved_items[-1], request_num2)
                                                saved_items.append(new_answer)
                                                print()
                                                print(f'Success:\nbase = {saved_items[-2]:.{default_float_value}f}\nexp = {request_num2:.{default_float_value}f}\nbase ^ exp = {new_answer:.{default_float_value}f}\n')

                                                print(f'{rerun_header}')
                                                for i in range(len(rerun_condition)):
                                                    print(f'{i+1}. {rerun_condition[i]}')
                                                print(f'{rerun_header}\n')
                                                print(f'{quit_str}')
                                                perform_another_operation_input: str = input('Do you wish to perform another operation: ')
                                                if perform_another_operation_input.isdigit():
                                                    int_perform_another_operation = int(perform_another_operation_input)
                                                    if int_perform_another_operation == 1:
                                                        print()
                                                        pass
                                                    elif int_perform_another_operation == 2:
                                                        run_calculator = False
                                                        print()
                                                    else:
                                                        print(f'Error:\nSelection {int_perform_another_operation} is not valid expected 1 - 2')

                                                elif perform_another_operation_input in quit_list:
                                                    print(f'\n{settings_warning_msg}\n')
                                                    run_calculator = False
                                            else:
                                                print(f'Error:\nSelection {select_operand} is not valid expected 1-2')                                                    

                                        except ValueError:
                                            print(f'{string_error_msg}\n')


                                    elif int_reuse_input == 2:
                                        power_arithmetic()
                                        print(f'{rerun_header}')
                                        for i in range(len(rerun_condition)):
                                            print(f'{i+1}. {rerun_condition[i]}')
                                        print(f'{rerun_header}\n')
                                        print(f'{quit_str}')
                                        perform_another_operation_input: str = input('Do you wish to perform another operation: ')
                                        if perform_another_operation_input.isdigit():
                                            int_perform_another_operation = int(perform_another_operation_input)
                                            if int_perform_another_operation == 1:
                                                print()
                                                pass
                                            elif int_perform_another_operation == 2:
                                                run_calculator = False
                                                print()
                                            else:
                                                print(f'Error:\nSelection {int_perform_another_operation} is not valid expected 1 - 2')
                                                                                
                                    else:
                                        print(f'Error:\nSelection {int_reuse_input} is not valid expected 1 - 2\n')

                                elif reuse_input in quit_list:
                                    run_calculator = False
                                    print()

                                else:
                                    print(f'{string_error_msg}')                                
                            except ValueError:
                                print(f'{string_error_msg}')


                    #Logrithm
                    elif int_operation_input == 9:
                        if len(saved_items) < 1:
                            try:
                                logrithm_arithmetic()
                                print(f'{rerun_header}')
                                for i in range(len(rerun_condition)):
                                    print(f'{i+1}. {rerun_condition[i]}')
                                print(f'{rerun_header}\n')
                                print(f'{quit_str}')
                                perform_another_operation_input: str = input('Do you wish to perform another operation: ')
                                if perform_another_operation_input.isdigit():
                                    int_perform_another_operation = int(perform_another_operation_input)
                                    if int_perform_another_operation == 1:
                                        print()
                                        pass

                                    elif int_perform_another_operation == 2:
                                        run_calculator = False
                                        print()
                                    else:
                                        print(f'Error:\nSelection {int_perform_another_operation} is not valid expected 1 - 2')

                                elif perform_another_operation_input in quit_list:
                                    print(f'\n{settings_warning_msg}\n')
                                    run_calculator = False

                            except ValueError:
                                print(f'{string_error_msg}')

                        elif len(saved_items) > 0:
                            try:
                                print(f'Message: Operation is of the form')
                                print(f'base = {0:.{default_float_value}f}')
                                print(f'num = {0:.{default_float_value}f}')
                                print(f'Log_base ^ num = \n')

                                print(f'Message: Previous Result available: {saved_items[-1]}\n')
                                print(f'{reuse_header}')
                                for i in range(len(rerun_condition)):
                                    print(f'{i+1}. {rerun_condition[i]}')
                                print(f'{reuse_header}\n')
                                print(f'{quit_str}')
                                reuse_input: str = input('Do you want to reuse this result: ')
                                if reuse_input.isdigit():
                                    int_reuse_input = int(reuse_input)
                                    if int_reuse_input == 1:
                                        
                                        print(f'\n{select_reuse_header}')
                                        for i in range(len(log_list)):
                                            print(f'{i+1}. {log_list[i]}')
                                        print(f'{select_reuse_header}\n')
                                        print(f'{quit_str}')
                                        try:
                                            select_operand: int = int(input('Select the operand to use: '))
                                            if select_operand == 1:
                                                print(f'\nMessage:\nbase = {saved_items[-1]:.{default_float_value}f}\n')
                                                print(f'{quit_str}')
                                                request_num2: float = float(input('Enter num: '))
                                                new_answer = math.log(request_num2,saved_items[-1])
                                                saved_items.append(new_answer)
                                                print()
                                                print(f'Success:\nbase = {saved_items[-2]:.{default_float_value}f}\nnum = {request_num2:.{default_float_value}f}\nLog_base ^ num = {new_answer:.{default_float_value}f}\n')

                                                print(f'{rerun_header}')
                                                for i in range(len(rerun_condition)):
                                                    print(f'{i+1}. {rerun_condition[i]}')
                                                print(f'{rerun_header}\n')
                                                print(f'{quit_str}')
                                                perform_another_operation_input: str = input('Do you wish to perform another operation: ')
                                                if perform_another_operation_input.isdigit():
                                                    int_perform_another_operation = int(perform_another_operation_input)
                                                    if int_perform_another_operation == 1:
                                                        print()
                                                        pass
                                                    elif int_perform_another_operation == 2:
                                                        run_calculator = False
                                                        print()
                                                    else:
                                                        print(f'Error:\nSelection {int_perform_another_operation} is not valid expected 1 - 2')

                                                elif perform_another_operation_input in quit_list:
                                                    print(f'\n{settings_warning_msg}\n')
                                                    run_calculator = False

                                            elif select_operand == 2:
                                                print(f'\nMessage:\nnum = {saved_items[-1]:.{default_float_value}f}\n')
                                                print(f'{quit_str}')
                                                request_num2: float = float(input('Enter base: '))
                                                new_answer = math.log(request_num2,saved_items[-1])
                                                saved_items.append(new_answer)
                                                print()
                                                print(f'Success:\nbase = {saved_items[-2]:.{default_float_value}f}\nexp = {request_num2:.{default_float_value}f}\nLog_base ^ exp = {new_answer:.{default_float_value}f}\n')

                                                print(f'{rerun_header}')
                                                for i in range(len(rerun_condition)):
                                                    print(f'{i+1}. {rerun_condition[i]}')
                                                print(f'{rerun_header}\n')
                                                print(f'{quit_str}')
                                                perform_another_operation_input: str = input('Do you wish to perform another operation: ')
                                                if perform_another_operation_input.isdigit():
                                                    int_perform_another_operation = int(perform_another_operation_input)
                                                    if int_perform_another_operation == 1:
                                                        print()
                                                        pass
                                                    elif int_perform_another_operation == 2:
                                                        run_calculator = False
                                                        print()
                                                    else:
                                                        print(f'Error:\nSelection {int_perform_another_operation} is not valid expected 1 - 2')

                                                elif perform_another_operation_input in quit_list:
                                                    print(f'\n{settings_warning_msg}\n')
                                                    run_calculator = False
                                            else:
                                                print(f'Error:\nSelection {select_operand} is not valid expected 1-2')                                                    

                                        except ValueError:
                                            print(f'Log_base ^ num = NaN\n')

                                        pass
                                    
                                    elif int_reuse_input == 2:
                                        logrithm_arithmetic()
                                        print(f'{rerun_header}')
                                        for i in range(len(rerun_condition)):
                                            print(f'{i+1}. {rerun_condition[i]}')
                                        print(f'{rerun_header}\n')
                                        print(f'{quit_str}')
                                        perform_another_operation_input: str = input('Do you wish to perform another operation: ')
                                        if perform_another_operation_input.isdigit():
                                            int_perform_another_operation = int(perform_another_operation_input)
                                            if int_perform_another_operation == 1:
                                                print()
                                                pass
                                            elif int_perform_another_operation == 2:
                                                run_calculator = False
                                                print()
                                            else:
                                                print(f'Error:\nSelection {int_perform_another_operation} is not valid expected 1 - 2')
                                                                                
                                    else:
                                        print(f'Error:\nSelection {int_reuse_input} is not valid expected 1 - 2\n')

                                elif reuse_input in quit_list:
                                    run_calculator = False
                                    print()

                                else:
                                    print(f'{string_error_msg}')                                
                            except ValueError:
                                print(f'{string_error_msg}')

                    #Return
                    elif int_operation_input == 10:
                        print(f'{rerun_header}')
                        for i in range(len(rerun_condition)):
                            print(f'{i+1}. {rerun_condition[i]}')
                        print(f'{rerun_header}\n')
                        print(f'{quit_str}')
                        perform_another_operation_input: str = input('Do you wish to perform another operation: ')
                        print()
                        if perform_another_operation_input.isdigit():
                            int_perform_another_operation = int(perform_another_operation_input)
                            if int_perform_another_operation == 1:
                                print()
                                pass

                            elif int_perform_another_operation == 2:
                                run_calculator = False
                                print()
                            else:
                                print(f'Error:\nSelection {int_perform_another_operation} is not valid expected 1 - 2')

                        elif perform_another_operation_input in quit_list:
                            print(f'\n{settings_warning_msg}\n')
                            run_calculator = False
                    ########

                    elif int_operation_input < 1 or int_operation_input > 10:
                        print(f'Error:\nSelection {int_operation_input} is not valid expected 1 - 10')

                elif operation_input in quit_list:
                    print(f'\n{settings_warning_msg}\n')
                    run_calculator = False
                else:
                    print(f'\n{string_error_msg}\n')


        #Settings Menu
        elif int_menu_select == 2:
            run_settings = True
            while run_settings:
                print(f'{settings_header}')
                for i in range(len(settings_menu)):
                    print(f'{i+1}. {settings_menu[i]}')
                print(f'{settings_header}\n')
                print(f'{quit_str}')
                choose_settings: str = input('Select a menu: ')
                if choose_settings.isdigit():
                    int_choose_settings = int(choose_settings)
                    if int_choose_settings == 1:
                        print(f'\nMessage: Settings shown below:')
                        for i in range(len(settings_view)):
                            print(f'{i+1}. {settings_view[i]}{default_float_value}')
                        print()

                    elif int_choose_settings == 2:
                        print()
                        print(f'{edit_calculator_header}')
                        for i in range(len(settings_view)):
                            print(f'{i+1}. {settings_view[i]}{default_float_value}')
                        print(f'{edit_calculator_header}\n')
                        print(f'{quit_str}')
                        select_input: str = input('Select the settings: ')
                        if select_input.isdigit():
                            int_select_input = int(select_input)
                            if int_select_input == 1:
                                print(f'{quit_str}')
                                new_default_value: str = input('Enter a new value for decimal places (0-9): ')
                                if new_default_value.isdigit():
                                    int_new_default_value = int(new_default_value)
                                    if int_new_default_value < 0 or int_new_default_value > 9:
                                        print(f'\nError: Decimal places must be between (0-9)\n')
                                    else:
                                        default_float_value = int_new_default_value
                                        print(f'\nSuccess: Settings Updated!\n')
                                        print(f'Message: Settings shown below:')
                                        for i in range(len(settings_view)):
                                            print(f'{i+1}. {settings_view[i]}{default_float_value}\n')

                                elif new_default_value in quit_str:
                                    print(f'\n{settings_warning_msg}\n')
                                    run_settings = False

                                else:
                                    print(f'\n{string_error_msg}\n')
                                    
                            else:
                                print(f'\nError:\nSelection {int_select_input} is not valid expected 1 - 1\n')

                        elif select_input in quit_str:
                            print(f'\n{settings_warning_msg}\n')
                            run_settings = False
                        else:
                            print(f'\n{string_error_msg}\n')

                    elif int_choose_settings == 3:
                        print()
                        run_settings = False

                    elif int_choose_settings < 1 or int_choose_settings > 3:
                        print(f'\nError:\nSelection {int_choose_settings} is not valid expected from 1 - 3\n')

                elif choose_settings in quit_str:
                    print(f'\n{settings_warning_msg}\n')
                    run_settings = False
                else:
                    print(f'\n{string_error_msg}\n')


        elif int_menu_select == 3:
            running_app = False

        elif int_menu_select < 1 or int_menu_select > 3:
            print(f'Error:\nSelection {int_menu_select} is not valid expected 1 - 3')

    elif menu_select in quit_list:
        running_app = False
    else:
        print(f'{quit_str}')