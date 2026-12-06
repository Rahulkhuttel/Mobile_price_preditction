import pandas as pd
from sklearn.preprocessing import OneHotEncoder,StandardScaler
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import r2_score,mean_absolute_error

mobile = pd.read_csv('old_phone_price.csv')

mobile['has_box'] = mobile['has_box'].map({'yes':1,'no':0})
mobile['has_bill'] = mobile['has_bill'].map({'yes':1,'no':0})

X = mobile.drop(columns='price_rs')
y = mobile['price_rs']
X_train,X_test,y_train,y_test = train_test_split(X,y,test_size=.2,random_state=42)

print(mobile.head())

cat = ['brand','condition']
num = ['age_months','ram_gb','storage_gb']
binary = ['has_bill','has_box']

enc = OneHotEncoder(drop='first' , sparse_output=False)

cat_train = enc.fit_transform(X_train[cat])
cat_test = enc.transform(X_test[cat])


scale = StandardScaler()
num_train = scale.fit_transform(X_train[num])
num_test = scale.transform(X_test[num])


def glue(cat_part,num_part,X_part):
    return pd.concat([
        pd.DataFrame(cat_part,columns=enc.get_feature_names_out()),
        pd.DataFrame(num_part,columns=num),
        X_part[binary].reset_index(drop=True)],axis=1
    )

    
train_ready = glue(cat_train,num_train,X_train)
test_ready = glue(cat_test,num_test,X_test)

model = LinearRegression().fit(train_ready,y_train)

pred = model.predict(test_ready)

print(round(mean_absolute_error(y_test,pred),2))
print(round(r2_score(y_test,pred),2))
print(model.intercept_)

for name,weight in zip(train_ready.columns,model.coef_):
    print(f'{name:22s} : {weight:8.2f}')

    mobile_info = pd.DataFrame([
    {
    'brand':'Samsung',
    'age_months':38,
    'ram_gb':8,
    'storage_gb':128,
    'condition':'like_new',
    'has_box':1,
    'has_bill':0
    }
    ])

pred_price = glue(enc.transform(mobile_info[cat]),scale.transform(mobile_info[num]),mobile_info)

p=model.predict(pred_price)[0]
print(round(p))