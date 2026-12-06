import pandas as pd
from flask import Flask,render_template,request
import joblib

saved = joblib.load('price.joblib')
model = saved['model']
enc = saved['enc']
scale = saved['scale']
cat = saved['cat']
num = saved['num']
binary = saved['binary']

app = Flask(__name__)

def glue(cat_part,num_part,x_part):
    
    return pd.concat([
        pd.DataFrame(cat_part,columns=enc.get_feature_names_out()),
        pd.DataFrame(num_part,columns=num),
        x_part[binary]],axis=1
        )

def check(a):
    if a.strip().lower()=='yes':
        return 1
    else:
        return 0

@app.route('/', methods = ['GET','POST'])
def home():
    price = None
    if request.method == 'POST':
        f = request.form
        mobile = pd.DataFrame([
            {
            'brand':f['brand'],
            'age_months':int(f['age_months']),
            'ram_gb':int(f['ram_gb']),
            'storage_gb':int(f['storage_gb']),
            'condition':f['condition'],
            'has_box':check(f['has_box']),
            'has_bill':check(f['has_bill']),
        }])

        cat_part = enc.transform(mobile[cat])
        num_part = scale.transform(mobile[num])

        ready = glue(cat_part,num_part,mobile)

        price = int(round(float(model.predict(ready)[0])))
    
    return render_template('index.html' , price=price)

if __name__  == '__main__':
    app.run(debug=True)

    