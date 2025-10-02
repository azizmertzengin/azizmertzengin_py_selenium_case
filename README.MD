Requirements
Ortamda Python3 (3.12.10 versiyonunda test edildi, çalışıyor.) kurulu olmalı.

Aşağıdaki kütüphaneler pip yardımıyla kurulmalı.

pytest
pytest-html
selenium

Her şey hazır olduğunda aşağıdaki komut ile testler çalıştırılabilir. Aynı zamanda reports klasörü içerisine basit bir html raporu da oluşturmakta.
pytest --html=reports/test_report.html --self-contained-html -v ile çalıştırılabilir