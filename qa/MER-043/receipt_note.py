from pathlib import Path
p=Path("index.html")
s=p.read_text()
old="Your photo comes straight to us — you'll get an email confirming it arrived, and the staged photo returns by email."
if s.count(old)!=1:
    raise SystemExit("Check the source revision before applying the receipt wording")
p.write_text(s.replace(old,'Keep your receipt after uploading. Your staged photo returns by email.'))
