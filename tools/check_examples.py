"""Newly authored fixtures; never executes downloaded code."""
import pandas as pd

def run():
    left=pd.DataFrame({'key':['a','a'],'l':[1,2]})
    right=pd.DataFrame({'key':['a','a','a'],'r':[10,20,30]})
    merged=left.merge(right,on='key')
    assert len(merged)==6
    assert len(left.drop_duplicates().merge(right.drop_duplicates(),on='key'))==6
    assert len(merged.drop_duplicates(subset='key'))==1
    assert len(left.merge(right.drop_duplicates(subset='key'),on='key',validate='m:1'))==2
    assert len(left.merge(right,on='key',validate='m:m'))==6
    try:left.merge(right,on='key',validate='m:1')
    except pd.errors.MergeError:pass
    else:raise AssertionError('Expected cardinality check failure')
    def pair(r):
        return left.assign(n=left.groupby('key').cumcount()).merge(r.assign(n=r.groupby('key').cumcount()),on=['key','n'])
    assert len(pair(right))==2
    assert pair(right).r.tolist()!=pair(right.iloc[::-1]).r.tolist()
    return {'checks':8,'pandas':pd.__version__}
if __name__=='__main__':print(run())
