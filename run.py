import shutil
import pytest
import os
import webbrowser
from conf.setting import REPORT_TYPE

if __name__ == '__main__':

    if REPORT_TYPE == 'allure':
        pytest.main(
            ['-s',
             '-v',
             '--alluredir=./report/temp',       # 把 pytest 执行过程中产生的 Allure 原始测试结果保存到 report/temp 目录
             './testcase',                      # 测试用例的位置
             '--clean-alluredir',               # 在本次生成 Allure 测试结果之前，把之前 Allure 目录里的旧数据清理掉
             '--junitxml=./report/results.xml'  # 在执行 pytest 的同时，另外生成一份 JUnit XML 格式的测试结果
             ]
        )

        shutil.copy('./environment.xml', './report/temp')   # 把 environment.xml 复制到 report/temp 目录
        os.system(f'allure serve ./report/temp')                    # 终端执行allure serve ./report/temp

    elif REPORT_TYPE == 'tm':
        pytest.main([''
                     '-vs',
                     '--pytest-tmreport-name=testReport.html',  # 生成报告名字
                     '--pytest-tmreport-path=./report/tmreport' # 保存报告路径
                     ]
                    )

        # webbrowser.open_new_tab()为用浏览器打开 HTML 文件（testReport.html）
        webbrowser.open_new_tab(
            # os.getcwd()为获取当前项目所在的绝对路径
            os.getcwd() + '/report/tmreport/testReport.html'
        )
