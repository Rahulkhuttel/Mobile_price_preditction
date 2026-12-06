import joblib
import price_2 as p

joblib.dump({
    'model':p.model,
    'enc':p.enc,
    'scale':p.scale,
    'cat':p.cat,
    'num':p.num,
    'binary':p.binary,
}, 'price.joblib' )

print('saved -> price.joblib')