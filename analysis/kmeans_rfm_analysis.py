import pandas as pd, numpy as np, matplotlib
matplotlib.use("Agg"); import matplotlib.pyplot as plt
from matplotlib import font_manager
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans
from sklearn.metrics import silhouette_score
import sys
df=pd.read_csv(sys.argv[1])
R,F,M='최근구매경과일_Recency','연간구매빈도_Frequency','연간총지출액_만원_Monetary'
feats=[R,F,M]
for c in feats: df[c]=df[c].fillna(df[c].median())
X=StandardScaler().fit_transform(df[feats])
rows=[]
for k in range(2,11):
    km=KMeans(n_clusters=k,n_init=10,random_state=42).fit(X)
    rows.append((k,km.inertia_,silhouette_score(X,km.labels_)))
kt=pd.DataFrame(rows,columns=['K','inertia','silhouette']); print(kt.round(3).to_string(index=False))
kt.to_csv('k_table.csv',index=False)
plt.rcParams['font.family']='Noto Sans CJK KR'; plt.rcParams['axes.unicode_minus']=False
fig,ax=plt.subplots(1,2,figsize=(11,4))
ax[0].plot(kt.K,kt.inertia,'o-'); ax[0].axvline(4,ls='--',c='gray'); ax[0].set_title('엘보우 (Inertia)'); ax[0].set_xlabel('K')
ax[1].plot(kt.K,kt.silhouette,'o-',c='tab:orange'); ax[1].axvline(4,ls='--',c='gray'); ax[1].set_title('실루엣 점수'); ax[1].set_xlabel('K')
plt.tight_layout(); plt.savefig('k_selection.png',dpi=150)
km=KMeans(n_clusters=4,n_init=10,random_state=42).fit(X)
# 지출액 순으로 군집 번호 재정렬
order=df.assign(l=km.labels_).groupby('l')[M].mean().sort_values(ascending=False).index
mp={o:i for i,o in enumerate(order)}; df['cluster']=pd.Series(km.labels_).map(mp)
df.to_csv('customers_with_cluster.csv',index=False,encoding='utf-8-sig')
g=df.groupby('cluster')
summ=pd.DataFrame({'고객 수':g.size(),'고객 비중(%)':(g.size()/len(df)*100).round(1),
 '평균 지출액(만원)':g[M].mean().round(1),'평균 구매빈도(회/년)':g[F].mean().round(1),'평균 최근구매경과일(일)':g[R].mean().round(1)})
print(summ.to_string()); summ.to_csv('cluster_summary.csv',encoding='utf-8-sig')
print('\n--- 분포(중앙값/표준편차/최소/최대) ---')
for c in feats: print(c); print(g[c].agg(['median','std','min','max']).round(1).to_string())
print('\n--- 군집 변수로 안 쓴 것: 연령 / 채널 ---')
print(g['연령'].agg(['mean','median','std']).round(1).to_string())
print(pd.crosstab(df.cluster,df['주이용채널'],normalize='index').round(3).to_string())
print('전체 채널비율',df['주이용채널'].value_counts(normalize=True).round(3).to_dict())
print('\n객단가(지출/빈도):'); print((g[M].sum()/g[F].sum()).round(1).to_string())
from sklearn.metrics import silhouette_samples
s=silhouette_samples(X,km.labels_); df['sil']=s; print(df.groupby('cluster').sil.mean().round(3).to_string())
fig,axes=plt.subplots(1,3,figsize=(15,4))
for a,c,t in zip(axes,feats,['최근구매경과일(일)','연간 구매빈도(회)','연간 총지출액(만원)']):
    a.boxplot([df[df.cluster==i][c] for i in range(4)],tick_labels=[f'C{i}' for i in range(4)]); a.set_title(t)
plt.tight_layout(); plt.savefig('cluster_boxplot.png',dpi=150)
fig,ax=plt.subplots(figsize=(7,5))
for i in range(4):
    d=df[df.cluster==i]; ax.scatter(d[F],d[M],s=14,label=f'C{i}',alpha=.7)
ax.set_xlabel('연간 구매빈도(회)'); ax.set_ylabel('연간 총지출액(만원)'); ax.legend(); ax.set_title('구매빈도 × 지출액 (군집별)')
plt.tight_layout(); plt.savefig('cluster_scatter.png',dpi=150)
