def atm(num1):
    current_balance = 550000
    pin_code = 7520
    print('''choose 1: for language''')
    a = int(input('enter the number: '))
    
    while True:
        print('''choose 1: for English
choose 2: for Hindi
choose 3: for Korean
choose 4: for Japanese
choose 5: for Chinese
choose 6: for exit''')
        a = int(input('\n enter the options: '))
        
        # English
        if (a == 1):
            print("you have chosen English")
            while True:
                print('''\n choose 1: for international banking
choose 2: for domestic banking''')
                c = int(input('enter the option: '))
                if c == 1:
                    print('currently unavailable')
                if c == 2:
                    while True:
                        print('''choose 1: for saving account
choose 2: for current account
choose 3: for checking balance''')
                        d = int(input('enter the option: '))
                        if d == 1:
                            debit = int(input("enter the amount you want to debit: "))
                            if debit > current_balance:
                                print('rejected! due to insufficient balance: ', current_balance)
                                break
                            
                            no_of_attempt = 3
                            attempt_count = 0
                            
                            while attempt_count < no_of_attempt:
                                pin_number = int(input('enter the 4 digit pin number: '))
                                if pin_code == pin_number:
                                    break
                                else:
                                    attempt_count += 1
                                    print(f'Wrong PIN. Attempts used: {attempt_count}')
                            
                            if attempt_count == no_of_attempt:
                                print("you are out of attempts, your atm is now locked for 24 hrs")
                            else:
                                current_balance -= debit
                                print("your money: ", debit)
                                print("Remaining balance: ", current_balance)
                                       
                        if d == 2:
                            debit = int(input("enter the amount you want to debit: "))
                            if debit > current_balance:
                                print('rejected! due to insufficient balance: ', current_balance)
                                break
                            
                            no_of_attempt = 3
                            attempt_count = 0
                            
                            while attempt_count < no_of_attempt:
                                pin_number = int(input('enter the 4 digit pin number: '))
                                if pin_code == pin_number:
                                    break
                                else:
                                    attempt_count += 1
                                    print(f'Wrong PIN. Attempts used: {attempt_count}')
                            
                            if attempt_count == no_of_attempt:
                                print("you are out of attempts, your atm is now locked for 24 hrs")
                            else:
                                current_balance -= debit
                                print("your money: ", debit)
                                print("Remaining balance: ", current_balance)
                                
                        if d == 3:
                            print("your current balance: ", current_balance)

        # Hindi (हिन्दी)
        if (a == 2):
            print("आपने हिंदी चुनी है")
            while True:
                print('''\n चुनें 1: अंतर्राष्ट्रीय बैंकिंग के लिए
चुनें 2: घरेलू बैंकिंग के लिए''')
                c = int(input('विकल्प दर्ज करें: '))
                if c == 1:
                    print('वर्तमान में अनुपलब्ध')
                if c == 2:
                    while True:
                        print('''चुनें 1: बचत खाता के लिए
चुनें 2: चालू खाता के लिए
चुनें 3: शेष राशि जांचने के लिए''')
                        d = int(input('विकल्प दर्ज करें: '))
                        if d == 1:
                            debit = int(input("वह राशि दर्ज करें जिसे आप निकालना चाहते हैं: "))
                            if debit > current_balance:
                                print('अस्वीकृत! अपर्याप्त शेष के कारण: ', current_balance)
                                break
                            
                            no_of_attempt = 3
                            attempt_count = 0
                            
                            while attempt_count < no_of_attempt:
                                pin_number = int(input('4 अंकों का पिन नंबर दर्ज करें: '))
                                if pin_code == pin_number:
                                    break
                                else:
                                    attempt_count += 1
                                    print(f'गलत पिन। उपयोग किए गए प्रयास: {attempt_count}')
                            
                            if attempt_count == no_of_attempt:
                                print("आप प्रयासों से बाहर हैं, आपका एटीएम अब 24 घंटे के लिए लॉक हो गया है")
                            else:
                                current_balance -= debit
                                print("आपके पैसे: ", debit)
                                print("शेष राशि: ", current_balance)
                                       
                        if d == 2:
                            debit = int(input("वह राशि दर्ज करें जिसे आप निकालना चाहते हैं: "))
                            if debit > current_balance:
                                print('अस्वीकृत! अपर्याप्त शेष के कारण: ', current_balance)
                                break
                            
                            no_of_attempt = 3
                            attempt_count = 0
                            
                            while attempt_count < no_of_attempt:
                                pin_number = int(input('4 अंकों का पिन नंबर दर्ज करें: '))
                                if pin_code == pin_number:
                                    break
                                else:
                                    attempt_count += 1
                                    print(f'गलत पिन। उपयोग किए गए प्रयास: {attempt_count}')
                            
                            if attempt_count == no_of_attempt:
                                print("आप प्रयासों से बाहर हैं, आपका एटीएम अब 24 घंटे के लिए लॉक हो गया है")
                            else:
                                current_balance -= debit
                                print("आपके पैसे: ", debit)
                                print("शेष राशि: ", current_balance)
                                
                        if d == 3:
                            print("आपकी वर्तमान शेष राशि: ", current_balance)

        # Korean (한국어)
        if a == 3:
            print("한국어를 선택하셨습니다")
            while True:
                print('''\n 1 선택: 국제 은행 업무
2 선택: 국내 은행 업무''')
                c = int(input('옵션 입력: '))
                if c == 1:
                    print('현재 이용 불가')
                if c == 2:
                    while True:
                        print('''1 선택: 예금 계좌
2 선택: 당좌 계좌
3 선택: 잔액 확인''')
                        d = int(input('옵션 입력: '))
                        if d == 1:
                            debit = int(input("출금하실 금액을 입력하세요: "))
                            if debit > current_balance:
                                print('거절! 잔액 부족: ', current_balance)
                                break
                            
                            no_of_attempt = 3
                            attempt_count = 0
                            
                            while attempt_count < no_of_attempt:
                                pin_number = int(input('4자리 PIN 번호 입력: '))
                                if pin_code == pin_number:
                                    break
                                else:
                                    attempt_count += 1
                                    print(f'잘못된 PIN. 사용된 시도 횟수: {attempt_count}')
                            
                            if attempt_count == no_of_attempt:
                                print("시도 횟수를 초과하셨습니다, ATM이 24시간 동안 잠겼습니다")
                            else:
                                current_balance -= debit
                                print("출금 금액: ", debit)
                                print("잔여 잔액: ", current_balance)
                                       
                        if d == 2:
                            debit = int(input("출금하실 금액을 입력하세요: "))
                            if debit > current_balance:
                                print('거절! 잔액 부족: ', current_balance)
                                break
                            
                            no_of_attempt = 3
                            attempt_count = 0
                            
                            while attempt_count < no_of_attempt:
                                pin_number = int(input('4자리 PIN 번호 입력: '))
                                if pin_code == pin_number:
                                    break
                                else:
                                    attempt_count += 1
                                    print(f'잘못된 PIN. 사용된 시도 횟수: {attempt_count}')
                            
                            if attempt_count == no_of_attempt:
                                print("시도 횟수를 초과하셨습니다, ATM이 24시간 동안 잠겼습니다")
                            else:
                                current_balance -= debit
                                print("출금 금액: ", debit)
                                print("잔여 잔액: ", current_balance)
                                
                        if d == 3:
                            print("현재 잔액: ", current_balance)

        # Japanese (日本語)
        if a == 4:
            print("日本語を選択しました")
            while True:
                print('''\n 1 選択: 国際銀行業務
2 選択: 国内銀行業務''')
                c = int(input('オプション入力: '))
                if c == 1:
                    print('現在利用できません')
                if c == 2:
                    while True:
                        print('''1 選択: 普通預金口座
2 選択: 当座預金口座
3 選択: 残高照会''')
                        d = int(input('オプション入力: '))
                        if d == 1:
                            debit = int(input("引き出したい金額を入力してください: "))
                            if debit > current_balance:
                                print('拒否! 残高不足: ', current_balance)
                                break
                            
                            no_of_attempt = 3
                            attempt_count = 0
                            
                            while attempt_count < no_of_attempt:
                                pin_number = int(input('4桁のPIN番号を入力: '))
                                if pin_code == pin_number:
                                    break
                                else:
                                    attempt_count += 1
                                    print(f'間違ったPIN。試行回数: {attempt_count}')
                            
                            if attempt_count == no_of_attempt:
                                print("試行回数を超えました、ATMは24時間ロックされました")
                            else:
                                current_balance -= debit
                                print("お引き出し金額: ", debit)
                                print("残高: ", current_balance)
                                       
                        if d == 2:
                            debit = int(input("引き出したい金額を入力してください: "))
                            if debit > current_balance:
                                print('拒否! 残高不足: ', current_balance)
                                break
                            
                            no_of_attempt = 3
                            attempt_count = 0
                            
                            while attempt_count < no_of_attempt:
                                pin_number = int(input('4桁のPIN番号を入力: '))
                                if pin_code == pin_number:
                                    break
                                else:
                                    attempt_count += 1
                                    print(f'間違ったPIN。試行回数: {attempt_count}')
                            
                            if attempt_count == no_of_attempt:
                                print("試行回数を超えました、ATMは24時間ロックされました")
                            else:
                                current_balance -= debit
                                print("お引き出し金額: ", debit)
                                print("残高: ", current_balance)
                                
                        if d == 3:
                            print("現在の残高: ", current_balance)

        # Chinese (中文)
        if a == 5:
            print("您已选择中文")
            while True:
                print('''\n 选择 1: 国际银行业务
选择 2: 国内银行业务''')
                c = int(input('输入选项: '))
                if c == 1:
                    print('当前不可用')
                if c == 2:
                    while True:
                        print('''选择 1: 储蓄账户
选择 2: 活期账户
选择 3: 查询余额''')
                        d = int(input('输入选项: '))
                        if d == 1:
                            debit = int(input("请输入要取款的金额: "))
                            if debit > current_balance:
                                print('拒绝! 余额不足: ', current_balance)
                                break
                            
                            no_of_attempt = 3
                            attempt_count = 0
                            
                            while attempt_count < no_of_attempt:
                                pin_number = int(input('输入4位PIN码: '))
                                if pin_code == pin_number:
                                    break
                                else:
                                    attempt_count += 1
                                    print(f'错误的PIN。已使用的尝试次数: {attempt_count}')
                            
                            if attempt_count == no_of_attempt:
                                print("尝试次数已用完，您的ATM已被锁定24小时")
                            else:
                                current_balance -= debit
                                print("取款金额: ", debit)
                                print("剩余余额: ", current_balance)
                                       
                        if d == 2:
                            debit = int(input("请输入要取款的金额: "))
                            if debit > current_balance:
                                print('拒绝! 余额不足: ', current_balance)
                                break
                            
                            no_of_attempt = 3
                            attempt_count = 0
                            
                            while attempt_count < no_of_attempt:
                                pin_number = int(input('输入4位PIN码: '))
                                if pin_code == pin_number:
                                    break
                                else:
                                    attempt_count += 1
                                    print(f'错误的PIN。已使用的尝试次数: {attempt_count}')
                            
                            if attempt_count == no_of_attempt:
                                print("尝试次数已用完，您的ATM已被锁定24小时")
                            else:
                                current_balance -= debit
                                print("取款金额: ", debit)
                                print("剩余余额: ", current_balance)
                                
                        if d == 3:
                            print("当前余额: ", current_balance)
        
        if a == 6:
            break

start_input = input('enter "start" to start atm: ')
if start_input.lower() == 'start':
    atm(1)
elif start_input == '1':
    atm(1)
else:
    print("Invalid input. Please enter 'start' or '1'")