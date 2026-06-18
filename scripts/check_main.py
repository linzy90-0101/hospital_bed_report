import os
os.chdir(r'c:\个人文件\学习\人工智能\workspace_homework\hospital_bed_report')
content = open('frontend/hospital-bed-report.html', 'r', encoding='utf-8').read()
print('Size:', len(content))
print('Has hospital_departments:', 'hospital_departments' in content)
print('Has getHospitalsForRegion:', 'getHospitalsForRegion' in content)
print('Has 玛丽医院:', '玛丽医院' in content)