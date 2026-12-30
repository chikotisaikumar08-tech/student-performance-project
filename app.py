"""Student Performance Dashboard - Streamlit application."""

import io
import time
import numpy as np
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import streamlit as st
from data import ACADEMIC, DASHBOARD, SEED, generate_data, load_csv, append_manual
from algebra import *
from equations import *

st.set_page_config(page_title="Student Performance Dashboard", layout="wide")
st.markdown("""
<style>
[data-testid="stAppViewContainer"]{background:#eef7ff;}
[data-testid="stAppViewContainer"] .main,
[data-testid="stMain"]{
color:#17365d!important;
}
[data-testid="stMain"] h1,
[data-testid="stMain"] h2,
[data-testid="stMain"] h3,
[data-testid="stMain"] h4,
[data-testid="stMain"] p,
[data-testid="stMain"] label,
[data-testid="stMain"] span,
[data-testid="stMain"] [data-testid="stMarkdownContainer"]{
color:#17365d!important;
}
.hero h1,
.hero b,
.hero td,
.hero p,
.hero span{
color:#ffffff!important;
}
[data-testid="stMain"] [data-testid="stAlert"],
[data-testid="stMain"] [data-testid="stDataFrame"],
[data-testid="stMain"] [data-testid="stTable"]{
color:#17365d!important;
background:#ffffff!important;
}
[data-testid="stMain"] [data-testid="stDataFrame"] *,
[data-testid="stMain"] [data-testid="stTable"] *{
color:#17365d!important;
}
[data-testid="stMain"] code{
background:#edf5fb!important;
color:#153c92!important;
}
[data-testid="stMain"] input,
[data-testid="stMain"] textarea{
color:#17365d!important;
background:#ffffff!important;
}
[data-testid="stMain"] button{
color:#17365d!important;
background:#ffffff!important;
border:1px solid #9fc6ed!important;
}
[data-testid="stMain"] button[kind="primary"]{
background:#2472e3!important;
color:#ffffff!important;
}
[data-testid="stMain"] [data-baseweb="select"] > div{
background:#ffffff!important;
color:#17365d!important;
}
[data-testid="stMain"] [data-testid="stPlotlyChart"]{
background:#ffffff!important;
border-radius:14px;
padding:8px;
box-shadow:0 4px 16px #7aa4c633;
overflow:hidden;
}
[data-testid="stMain"] [data-testid="stDataFrame"]{
border-radius:12px;
overflow:hidden;
}
[data-testid="stSidebar"]{background:#f8fcff;}
[data-testid="stSidebar"] [data-testid="stMarkdownContainer"] p,
[data-testid="stSidebar"] h2,
[data-testid="stSidebar"] h3,
[data-testid="stSidebar"] [role="radiogroup"] label,
[data-testid="stSidebar"] [role="radiogroup"] label p,
[data-testid="stSidebar"] [role="radiogroup"] span{
color:#153c92!important; opacity:1!important;
}
[data-testid="stSidebar"] button,
[data-testid="stSidebar"] [data-testid="stFileUploaderDropzone"] p{
color:#153c92!important;
}
[data-testid="stSidebar"] [data-testid="stFileUploader"] button{
background:#2472e3!important;
color:white!important;
border:0!important;
}
[data-testid="stSidebar"] [data-testid="stFileUploader"] button p,
[data-testid="stSidebar"] [data-testid="stFileUploader"] button span{
color:white!important;
}
[data-testid="stSidebar"] [role="radiogroup"] label{
background:#ffffff; border:1px solid #d9eafa; border-radius:10px;
padding:7px 10px; margin:3px 0; min-height:38px;
}
[data-testid="stSidebar"] [role="radiogroup"] label:has(input:checked){
background:#2472e3!important; border-color:#2472e3!important;
}
[data-testid="stSidebar"] [role="radiogroup"] label:has(input:checked) p,
[data-testid="stSidebar"] [role="radiogroup"] label:has(input:checked) span{
color:white!important;
}
.hero{background:linear-gradient(120deg,#153c92,#0f78ba,#16b8bd);color:white;
padding:28px;border-radius:18px;margin-bottom:18px;box-shadow:0 8px 24px #1d4ed833;}
.card{background:white;border-radius:16px;padding:18px;box-shadow:0 5px 18px #7aa4c633;}
.kpi{background:linear-gradient(135deg,#2472e3,#54c7d3);color:white;border-radius:14px;
padding:18px;min-height:104px;box-shadow:0 5px 15px #1d4ed833;}
.formula{background:#edf8ff;border-left:5px solid #2472e3;padding:12px;border-radius:8px;}
.stMetric{background:white;border-radius:12px;padding:10px;}
</style>
""", unsafe_allow_html=True)

if "df" not in st.session_state:
    st.session_state.df = generate_data()
df = st.session_state.df

with st.sidebar:
    st.markdown("## 🎓 Academic Portal")
    page = st.radio("Navigation", [
        "Overview", "Students", "Performance", "Attendance", "Dropout Analysis",
        "Reports", "Patterns", "Equations Lab", "Verification",
    ])
    st.markdown("### Linear Algebra")
    st.caption("Patterns • Equations Lab • Verification")
    st.markdown("---")
    uploaded = st.file_uploader("Upload student CSV", type=["csv"])
    if uploaded:
        try:
            st.session_state.df = load_csv(uploaded)
            st.success("CSV loaded successfully.")
            df = st.session_state.df
        except Exception as exc:
            st.error(str(exc))
    st.caption("All data is synthetic and illustrative.")

st.markdown("""
<div class="hero"><table width="100%"><tr><td><h1>🎓 Student Performance Dashboard</h1>
<b>Insights for Better Learning | Data Driven Decisions</b></td>
<td align="right">Academic Session 2026 - 2027<br>Synthetic data</td></tr></table></div>
""", unsafe_allow_html=True)

def formula(title, text, matrix=""):
    st.markdown(f'<div class="formula"><b>{title}</b><br>{text}<br><code>{matrix}</code></div>',
                unsafe_allow_html=True)

def module_explanation(formula_text, meaning, inputs, steps, result, verification):
    st.markdown("#### Formula")
    st.code(formula_text)
    st.markdown("**Plain-English meaning:** " + meaning)
    st.markdown("**Input:** " + inputs)
    st.markdown("**Steps:** " + steps)
    st.markdown("**Result:** " + result)
    st.markdown("**Verification:** " + verification)

def metric_predictions(df):
    features=["attendance_pct","internal1","internal2","assignment","lab","study_hours","cgpa"]
    X=df[features].to_numpy(float)
    y=df.target_final_score.to_numpy(float)
    split=int(.8*len(df))
    mean=X[:split].mean(axis=0)
    std=np.where(X[:split].std(axis=0)<1e-12,1.0,X[:split].std(axis=0))
    train=np.column_stack([np.ones(split),(X[:split]-mean)/std])
    test=np.column_stack([np.ones(len(df)-split),(X[split:]-mean)/std])
    weights=gaussian_elimination(train.T@train,train.T@y[:split])
    predicted=np.clip(test@weights,0,100)
    actual=y[split:]
    mae=float(np.mean(np.abs(actual-predicted)))
    rmse=float(np.sqrt(np.mean((actual-predicted)**2)))
    r2=float(1-np.sum((actual-predicted)**2)/np.sum((actual-actual.mean())**2))
    return mae,rmse,r2,predicted,actual

def card(title, fig):
    st.markdown(f"### {title}")
    st.plotly_chart(fig, use_container_width=True)

def vector_norm(vector):
    return np.sqrt(np.sum(np.asarray(vector, float)**2))

if page == "Overview":
    dropped = int(df["dropped_out"].sum()) if "dropped_out" in df else 0
    completed = len(df)-dropped
    kpis = [
        ("Total Students", len(df), ""),
        ("Completed / Not Dropped", completed, f"{completed/len(df):.1%}"),
        ("Dropped Out", dropped, f"{dropped/len(df):.1%}"),
        ("Avg. CGPA", f"{df['cgpa'].mean():.2f}", ""),
        ("Avg. Attendance Rate", f"{df['attendance_pct'].mean():.1f}%", ""),
    ]
    cols = st.columns(5)
    for col, (label, value, pct) in zip(cols, kpis):
        col.markdown(f'<div class="kpi"><b>{label}</b><h2>{value}</h2>{pct}</div>', unsafe_allow_html=True)
    c1, c2, c3 = st.columns(3)
    bins = ["<5.0","5.0-5.9","6.0-6.9","7.0-7.9","8.0-8.9","9.0-10.0"]
    labels = pd.cut(df["cgpa"], [-np.inf,5,6,7,8,9,np.inf], labels=bins)
    counts = labels.value_counts().reindex(bins, fill_value=0)
    fig = px.bar(x=bins, y=counts, text=counts, color_discrete_sequence=["#2f7de1"])
    fig.update_layout(showlegend=False, plot_bgcolor="white")
    c1.plotly_chart(fig, use_container_width=True)
    if "dropped_out" in df:
        donut = px.pie(df, names="dropped_out", hole=.62,
                       color_discrete_sequence=["#16b8bd","#ef6aa3"])
        donut.update_traces(textposition="inside")
        c2.plotly_chart(donut, use_container_width=True)
    else:
        c2.info("Dropout charts hidden: dashboard-only columns are missing.")
    bands = ["<60","60-70","70-80","80-90",">90"]
    group = pd.cut(df.attendance_pct, [-np.inf,60,70,80,90,np.inf], labels=bands)
    summary = df.assign(band=group).groupby("band", observed=True)[["cgpa","attendance_pct"]].mean()
    fig = go.Figure()
    fig.add_trace(go.Scatter(x=bands,y=[summary.loc[b,"cgpa"] if b in summary.index else 0 for b in bands],
                             name="CGPA",mode="lines+markers"))
    fig.add_trace(go.Scatter(x=bands,y=[summary.loc[b,"attendance_pct"] if b in summary.index else 0 for b in bands],
                             name="Attendance",mode="lines+markers",yaxis="y2"))
    fig.update_layout(yaxis=dict(title="CGPA"),yaxis2=dict(title="Attendance",overlaying="y",side="right"))
    c3.plotly_chart(fig, use_container_width=True)
    c1,c2,c3 = st.columns(3)
    corr_cols = ["attendance_pct","internal1","internal2","assignment","lab","study_hours","cgpa"]
    corr = df[corr_cols].corrwith(df["dropped_out"]) if "dropped_out" in df else pd.Series(dtype=float)
    fig = px.bar(x=corr.values,y=corr.index,orientation="h",
                 color=corr.values, color_continuous_scale=["#ef6aa3","#2f7de1"])
    c1.plotly_chart(fig, use_container_width=True)
    if "stress" in df:
        psych = df[["stress","anxiety","self_confidence","motivation","social_support"]].mean()
        psych = pd.Series([psych["stress"],psych["anxiety"],1-psych["self_confidence"],
                           1-psych["motivation"],1-psych["social_support"]],
                          index=["Stress","Anxiety","Low confidence","Low motivation","Low support"])
        radar = go.Figure(go.Scatterpolar(r=psych.tolist()+[psych.iloc[0]],
                                          theta=psych.index.tolist()+[psych.index[0]],fill="toself"))
        radar.update_layout(polar=dict(radialaxis=dict(range=[0,1])))
        c2.plotly_chart(radar, use_container_width=True)
        mental = (df[["stress","anxiety","self_confidence","motivation","social_support"]].mean(axis=1)
                  .pipe(lambda s: pd.cut(s,[0,.33,.66,1],labels=["Low","Moderate","High"],include_lowest=True)))
        c3.plotly_chart(px.pie(names=mental.value_counts().index,values=mental.value_counts().values,
                                hole=.6,color_discrete_sequence=["#16b8bd","#f3c94d","#ef5b5b"]),
                        use_container_width=True)
        st.caption("Mental Health Status is an illustrative score, not a diagnosis.")

    module_explanation(
        "mean, percentage, correlation",
        "Overview KPIs and charts summarise the current synthetic dataset.",
        "All 200 synthetic student records.",
        "Calculate counts, averages, bins, correlations and dashboard charts.",
        "Five KPI cards and six calculated charts are shown above.",
        "All values are calculated from the active DataFrame.",
    )

elif page == "Students":
    module_explanation(
        "student_id -> student record",
        "This page validates and manages individual student records.",
        "Manual fields or an uploaded CSV.",
        "Enter/search records, validate required values, and compare two student IDs.",
        "The validated table and comparison chart are shown below.",
        "Duplicate IDs, missing fields and invalid ranges are rejected.",
    )
    st.markdown("### Data entry")
    with st.form("manual"):
        values = {}
        cols = st.columns(3)
        fields = ["student_id","name","attendance_pct","internal1","internal2","assignment","lab","study_hours","cgpa","target_final_score"]
        for i,f in enumerate(fields):
            values[f] = cols[i%3].text_input(f, value="1001" if f=="student_id" else "")
        submitted = st.form_submit_button("Add student")
        if submitted:
            try:
                row = values.copy()
                row["student_id"] = int(row["student_id"])
                for f in fields[2:]:
                    row[f] = float(row[f])
                row.update({c:df[c].iloc[-1] for c in DASHBOARD if c in df})
                st.session_state.df = append_manual(df,row)
                st.success("Student added.")
            except Exception as exc:
                st.error(str(exc))
    search = st.text_input("Search name or ID")
    show = df[df.astype(str).apply(lambda r:r.str.contains(search,case=False).any(),axis=1)] if search else df
    st.dataframe(show,use_container_width=True)
    ids = st.multiselect("Compare two students",df["student_id"].tolist(),max_selections=2)
    if len(ids)==2:
        selected=df[df.student_id.isin(ids)][["student_id","attendance_pct","internal1","internal2","assignment","lab","cgpa","target_final_score"]]
        st.plotly_chart(px.bar(selected.melt(id_vars="student_id"),x="variable",y="value",color="student_id",barmode="group"))

elif page == "Performance":
    module_explanation(
        "w = (XᵀX)⁻¹Xᵀy",
        "Least squares finds coefficients that minimise total squared prediction error.",
        "Seven academic features, split 80% training and 20% testing.",
        "Scale features using training mean/std, build the augmented matrix, solve, and predict.",
        "MAE, RMSE, R² and coefficients are shown below.",
        "Predictions are checked against the test targets; NumPy solve is used only on Verification.",
    )
    features=["attendance_pct","internal1","internal2","assignment","lab","study_hours","cgpa"]
    X=df[features].to_numpy(float)
    y=df.target_final_score.to_numpy(float)
    split=int(.8*len(df)); Xtr,Xte=X[:split],X[split:]; ytr,yte=y[:split],y[split:]
    train_mean=Xtr.mean(axis=0)
    train_std=Xtr.std(axis=0)
    train_std=np.where(train_std < 1e-12,1.0,train_std)
    Xtr_scaled=(Xtr-train_mean)/train_std
    Xte_scaled=(Xte-train_mean)/train_std
    Xtr_aug=np.column_stack([np.ones(len(Xtr)),Xtr_scaled])
    Xte_aug=np.column_stack([np.ones(len(Xte)),Xte_scaled])
    method=st.selectbox("Solver",["Gaussian elimination","Gauss-Jordan","LU with pivoting","Jacobi","Gauss-Seidel"])
    try:
        if method=="Gaussian elimination": w=gaussian_elimination(Xtr_aug.T@Xtr_aug,Xtr_aug.T@ytr)
        elif method=="Gauss-Jordan": w=gauss_jordan(Xtr_aug.T@Xtr_aug,Xtr_aug.T@ytr)
        elif method=="LU with pivoting": w=lu_pivot(Xtr_aug.T@Xtr_aug,Xtr_aug.T@ytr)
        else:
            w, iterations, status = iterative_solve(Xtr_aug.T@Xtr_aug,Xtr_aug.T@ytr,
                                                   "jacobi" if method=="Jacobi" else "gauss-seidel")
            st.caption(f"{status}; iterations: {iterations}")
        pred=np.clip(Xte_aug@w,0,100)
        mae=np.mean(np.abs(yte-pred)); rmse=np.sqrt(np.mean((yte-pred)**2))
        r2=1-np.sum((yte-pred)**2)/np.sum((yte-yte.mean())**2)
        c1,c2,c3=st.columns(3); c1.metric("MAE",f"{mae:.2f}");c2.metric("RMSE",f"{rmse:.2f}");c3.metric("R²",f"{r2:.3f}")
        st.plotly_chart(px.scatter(x=yte,y=pred,labels={"x":"Actual","y":"Predicted"}))
        st.write(pd.DataFrame({"feature":["Intercept"]+features,"coefficient":w}))
    except Exception as exc: st.error(str(exc))
    st.markdown("### Subject-wise performance")
    st.plotly_chart(px.box(df,melted if False else df[["internal1","internal2","assignment","lab"]],
                           points="all"))
    formula("Least squares", "w = (XᵀX)⁻¹Xᵀy, meaning the coefficients that minimise squared error.",
            "XᵀXw = Xᵀy")
    st.markdown("### Module 5 solver comparison")
    comparison=[]
    normal=Xtr_aug.T@Xtr_aug
    rhs=Xtr_aug.T@ytr
    for name, solver in [
        ("Gaussian", gaussian_elimination), ("Gauss-Jordan", gauss_jordan),
        ("LU pivoting", lu_pivot),
    ]:
        started=time.perf_counter()
        try:
            answer=solver(normal,rhs)
            residual=vector_norm(normal@answer-rhs)
            comparison.append([name,residual,time.perf_counter()-started,0,"Converged"])
        except Exception as exc:
            comparison.append([name,np.nan,time.perf_counter()-started,0,str(exc)])
    for name, method in [("Jacobi","jacobi"),("Gauss-Seidel","gauss-seidel")]:
        started=time.perf_counter()
        answer,iterations,status=iterative_solve(normal,rhs,method)
        comparison.append([name,vector_norm(normal@answer-rhs),time.perf_counter()-started,
                           iterations,status])
    st.dataframe(pd.DataFrame(comparison,columns=["Method","Residual","Time (s)","Iterations","Status"]),
                 use_container_width=True)

elif page=="Attendance":
    module_explanation(
        "attendance_pct < 75",
        "Students below 75% attendance are listed for academic support.",
        "Attendance percentage for every student.",
        "Plot the distribution, filter below 75%, and display the student list.",
        "Histogram and low-attendance table are shown below.",
        "The threshold is applied directly to validated attendance values.",
    )
    st.plotly_chart(px.histogram(df,x="attendance_pct",nbins=20,color_discrete_sequence=["#2f7de1"]))
    low=df[df.attendance_pct<75][["student_id","name","attendance_pct","cgpa"]]
    st.markdown("### Low-attendance students (<75%)")
    st.dataframe(low,use_container_width=True)
    formula("Attendance risk", "A value below 75% is flagged for academic support.",
            "attendance_pct < 75")

elif page=="Dropout Analysis":
    module_explanation(
        "correlation(feature, dropped_out)",
        "Correlation shows how strongly academic factors move with dropout.",
        "Academic features and optional dropped_out column.",
        "Calculate Pearson correlation and sort at-risk records.",
        "Correlation chart and at-risk table are shown below.",
        "Missing dashboard-only columns produce a friendly message.",
    )
    if "dropped_out" not in df:
        st.warning("Upload dashboard-only columns to view dropout analysis.")
    else:
        cols=["attendance_pct","internal1","internal2","assignment","lab","study_hours","cgpa"]
        corr=df[cols+["dropped_out"]].corr()["dropped_out"].drop("dropped_out")
        st.plotly_chart(px.bar(x=corr.values,y=corr.index,orientation="h"))
        risk=df.assign(risk=.35-.003*df.attendance_pct-.08*df.cgpa).sort_values("risk",ascending=False)
        st.dataframe(risk.head(20)[["student_id","name","attendance_pct","cgpa","risk"]])

elif page=="Reports":
    module_explanation(
        "predicted_score = X_scaled w",
        "The report exports test predictions and a class summary.",
        "Training/test academic features and final scores.",
        "Fit scaling on training data, solve with the custom Gaussian method, predict, and export.",
        "Download buttons produce prediction CSV and class report text.",
        "Absolute prediction errors are included in the exported CSV.",
    )
    features=["attendance_pct","internal1","internal2","assignment","lab","study_hours","cgpa"]
    X=df[features].to_numpy(float)
    y=df.target_final_score.to_numpy(float)
    split=int(.8*len(df))
    mean=X[:split].mean(axis=0)
    std=np.where(X[:split].std(axis=0)<1e-12,1.0,X[:split].std(axis=0))
    Xtrain=np.column_stack([np.ones(split),(X[:split]-mean)/std])
    Xtest=np.column_stack([np.ones(len(df)-split),(X[split:]-mean)/std])
    try:
        weights=gaussian_elimination(Xtrain.T@Xtrain,Xtrain.T@y[:split])
        predicted=np.clip(Xtest@weights,0,100)
        pred=df.iloc[split:][["student_id","name","target_final_score","cgpa","attendance_pct"]].copy()
        pred["predicted_score"]=predicted
        pred["absolute_error"]=np.abs(pred["target_final_score"]-pred["predicted_score"])
        st.download_button("Download student prediction CSV",pred.to_csv(index=False),"predictions.csv","text/csv")
    except Exception as exc:
        st.error(str(exc))
        st.stop()
    report=f"Class average final score: {df.target_final_score.mean():.2f}\nAverage attendance: {df.attendance_pct.mean():.2f}%"
    st.download_button("Download class report",report,"class_report.txt","text/plain")

elif page=="Patterns":
    st.markdown("## Modules 1-4, 6 and 10")
    module_explanation(
        "xbar = (1/m) sum x_i",
        "The class vector mean adds student vectors and divides by the number of students.",
        "Raw feature matrix with 200 students.",
        "Add vectors, divide by 200, and use RREF to find independent columns.",
        "Mean vector and basis dimension are shown below.",
        "RREF pivots and rank-nullity are checked on the same data.",
    )
    raw=df[["attendance_pct","internal1","internal2","assignment","lab","study_hours","cgpa"]].to_numpy()
    total=raw[:,1]+raw[:,2]
    raw2=np.column_stack([raw,total])
    R,pivots,independent,dim=basis_and_dimension(raw2)
    c1,c2=st.columns(2)
    c1.metric("Raw feature dimension",raw2.shape[1]); c2.metric("Basis dimension",dim)
    formula("Vector space", "Column addition and scalar multiplication form a vector space; RREF detects dependence.",
            f"Dimension = {dim}")
    st.write("Field axioms:",field_axioms_check(raw[0],raw[1],raw[2]))
    st.write("Span basis columns:",np.asarray(independent).shape)
    st.write("Marks percentage (scalar multiplication):",np.round(marks_percentage(raw[0,1:5]),2))
    mean,sumvec=vector_summary(raw)
    st.write("Class vector mean:",np.round(mean,2))
    formula("Centering", "H = I - (1/m)11ᵀ removes the mean from every feature.",
            f"H shape = {centering_matrix(len(raw)).shape}")
    range_basis,null_basis,rank=range_null_basis(raw2)
    st.write("Range basis shape:",range_basis.shape,"Null-space basis shape:",null_basis.shape)
    st.write("Rank:",rank,"Nullity:",null_basis.shape[1],"Rank + nullity:",
             rank+null_basis.shape[1],"Columns:",raw2.shape[1])
    gram=raw2.T@raw2
    st.write("XᵀX determinant:",determinant(gram))
    st.write("Cofactor determinant (first 3x3):",cofactor_3x3(raw2[:3,:3].T@raw2[:3,:3]))
    try:
        small=np.array([[4.,1.,2.],[0.,3.,1.],[2.,1.,5.]])
        adjoint=inverse_adjoint_3x3(small)
        gauss=inverse_gauss_jordan(small)
        st.write("Adjoint inverse check:",np.allclose(small@adjoint,np.eye(3)))
        st.write("Gauss-Jordan inverse check:",np.allclose(small@gauss,np.eye(3)))
    except Exception as exc:
        st.error(str(exc))
    C=np.corrcoef(raw,rowvar=False)
    vals,vecs=jacobi_eigen(C)
    st.write("Eigenvalues:",np.round(vals,4))
    st.write("Eigenvectors:",np.round(vecs,4))
    eigenspaces=[]
    for value in vals:
        _,pivots=rref(C-value*np.eye(C.shape[0]))
        eigenspaces.append([value,C.shape[0]-len(pivots)])
    st.write("Eigenvalue eigenspace dimensions:",eigenspaces)
    st.write("Diagonalisation error:",vector_norm(C-vecs@np.diag(vals)@vecs.T))
    st.write("Characteristic polynomial:",np.round(char_poly_faddeev(C),6))
    st.write("Eigenvector check:",np.round(np.max(np.abs(C@vecs-vecs@np.diag(vals))),8))
    Z=(raw-raw.mean(axis=0))/raw.std(axis=0)
    U,s,V=svd_from_eigen(Z)
    explained=s*s/(s*s).sum()
    st.plotly_chart(px.scatter(x=U[:,0],y=U[:,1],color=df["target_final_score"],
                               labels={"x":"PC1","y":"PC2","color":"Final score"}))
    st.write("Explained variance:",np.round(explained,4))
    st.write("SVD rebuild error:",vector_norm(Z-(U*s)@V.T))
    marks=df[["internal1","internal2","assignment","lab"]].to_numpy()
    k=2
    compressed=(U[:,:k]*s[:k])@V[:,:k].T
    st.write("Rank-k reconstruction shape:",compressed.shape)
    st.plotly_chart(px.imshow(marks[:20],text_auto=True,aspect="auto",title="Original marks heatmap"))
    st.plotly_chart(px.imshow(compressed[:20],text_auto=True,aspect="auto",title="Rank-2 compressed heatmap"))

elif page=="Equations Lab":
    st.markdown("## Modules 7-9")
    module_explanation(
        "(x-r1)(x-r2)(x-r3)=0",
        "Scores become roots of a polynomial; reciprocal equations contain z and 1/z.",
        "The first student's internal1, internal2 and assignment marks.",
        "Form the polynomial, test sequences, apply Vieta relations, and solve reciprocal factors.",
        "Polynomial, sequence, Vieta and reciprocal roots are shown below.",
        "Roots are checked against x, 1/x, y and 1/y.",
    )
    row=df.iloc[0]
    scores=np.array([row.internal1,row.internal2,row.assignment])
    p=polynomial_from_roots(scores)
    st.write("Score polynomial:",np.round(p,4))
    st.write("Sequence type:",sequence_type(scores))
    ap,gp=next_ap_gp(scores)
    st.write("Next AP targets:",np.round(ap,2),"Next GP targets:",np.round(gp,2))
    a,b=simplify_surd(np.sum(scores*scores))
    st.write("Mark-vector length:",f"{a}*sqrt({b})")
    st.write("Rationalised unit vector:",np.round(rationalized_unit(scores),6))
    gram_2=np.array([[row.internal1,row.internal2],[row.internal2,row.assignment]])
    trace=gram_2[0,0]+gram_2[1,1]
    det=gram_2[0,0]*gram_2[1,1]-gram_2[0,1]*gram_2[1,0]
    discriminant=trace*trace-4*det
    st.write("2x2 Gram matrix:",gram_2)
    st.write("Exact eigenvalues:",
             f"({trace} + sqrt({discriminant}))/2",f"({trace} - sqrt({discriminant}))/2")
    shifted=scores-scores.mean()
    scaled=scores*(100/np.max(scores))
    st.write("Shifted roots:",np.round(shifted,2),"Scaled roots:",np.round(scaled,2))
    st.write("Negated roots:",-scores)
    if np.any(scores == 0):
        st.error("Reciprocal roots are unavailable because at least one score is zero.")
    else:
        st.write("Reciprocal roots:",np.round(1/scores,4))
    conjugate=np.array([3+np.sqrt(2),3-np.sqrt(2)])
    st.write("Conjugate-surd quadratic:",np.round(polynomial_from_roots(conjugate),4))
    st.markdown("### Vieta and symmetric functions")
    correlation=np.corrcoef(raw if False else df[["internal1","internal2","assignment"]],rowvar=False)
    cubic=char_poly_faddeev(correlation)
    roots=np.sort(jacobi_eigen(correlation)[0])
    st.write("Cubic characteristic polynomial:",np.round(cubic,6))
    st.write("Sum roots vs trace:",np.sum(roots),np.trace(correlation))
    principal = [
        correlation[i,i]*correlation[j,j]-correlation[i,j]*correlation[j,i]
        for i,j in [(0,1),(0,2),(1,2)]
    ]
    st.write("Pairwise sum vs principal minors:",
             np.sum(roots[0]*roots[1]+roots[0]*roots[2]+roots[1]*roots[2]),
             np.sum(principal))
    st.write("Product roots vs determinant:",
             np.prod(roots),determinant(correlation))
    st.write("Sum of squares:",np.sum(roots*roots),"vs trace²-2e2:",
             np.trace(correlation)**2-2*np.sum(principal))
    try:
        x,y,k1,k2,c,roots=reciprocal_consistency(row.internal1,row.internal2,row.assignment)
        st.write("Consistency indices:",k1,k2)
        st.write("Quartic coefficients:",c)
        st.write("Roots:",np.round(roots,4))
        st.write("Substitution/factorisation roots:",np.round(reciprocal_solve(k1,k2),4))
        st.write("Reciprocal symmetry check:",np.allclose(c,np.flip(c)))
        st.write("Roots verify x, 1/x, y, 1/y:",
                 np.allclose(np.sort(np.round(roots,8)),np.sort(np.round([x,1/x,y,1/y],8))))
        st.plotly_chart(px.scatter(x=np.real(roots),y=np.imag(roots),title="Reciprocal quartic roots"))
    except Exception as exc: st.error(str(exc))
    formula("Reciprocal equation",
            "The quartic is unchanged when z is replaced by 1/z.",
            "(z²-k₁z+1)(z²-k₂z+1)=0")

elif page=="Verification":
    st.markdown("## My result vs NumPy")
    module_explanation(
        "A w = b",
        "The custom Gaussian solver is checked against NumPy's reference solve.",
        "A 2x2 matrix and a 2-element vector.",
        "Run Gaussian elimination, NumPy solve, determinant, inverse and eigen comparisons.",
        "Errors and pass/fail checks are shown below.",
        "All values are compared with NumPy.",
    )
    A=np.array([[4.,1.],[2.,3.]])
    b=np.array([1.,2.])
    mine=gaussian_elimination(A,b); numpy=np.linalg.solve(A,b)
    st.write("Gaussian result:",mine,"NumPy:",numpy,"error:",np.linalg.norm(mine-numpy))
    det_mine=determinant(A); st.write("Determinant:",det_mine,"NumPy:",np.linalg.det(A),
                                          "pass:",np.isclose(det_mine,np.linalg.det(A)))
    inv_mine=inverse_gauss_jordan(A); st.write("Inverse error:",np.linalg.norm(A@inv_mine-np.eye(2)))
    st.write("Eigenvalue error:",
             np.linalg.norm(np.sort(jacobi_eigen(np.corrcoef(df[["internal1","internal2"]],rowvar=False))[0])-np.linalg.eigvalsh(np.corrcoef(df[["internal1","internal2"]],rowvar=False))))
    mae,rmse,r2,predicted,actual=metric_predictions(df)
    st.markdown("### Prediction metrics")
    st.write("MAE:",f"{mae:.4f}","RMSE:",f"{rmse:.4f}","R²:",f"{r2:.4f}")
    reference=np.linalg.lstsq(
        np.column_stack([np.ones(int(.8*len(df))),
                         (df[["attendance_pct","internal1","internal2","assignment","lab","study_hours","cgpa"]].to_numpy(float)[:int(.8*len(df))]-df[["attendance_pct","internal1","internal2","assignment","lab","study_hours","cgpa"]].to_numpy(float)[:int(.8*len(df))].mean(axis=0))/np.where(df[["attendance_pct","internal1","internal2","assignment","lab","study_hours","cgpa"]].to_numpy(float)[:int(.8*len(df))].std(axis=0)<1e-12,1.0,df[["attendance_pct","internal1","internal2","assignment","lab","study_hours","cgpa"]].to_numpy(float)[:int(.8*len(df))].std(axis=0))]),
        df.target_final_score.to_numpy(float)[:int(.8*len(df))],rcond=None)[0]
    st.write("NumPy least-squares comparison:",
             "PASS" if np.allclose(predicted,np.clip(np.column_stack([np.ones(len(df)-int(.8*len(df))),
                 (df[["attendance_pct","internal1","internal2","assignment","lab","study_hours","cgpa"]].to_numpy(float)[int(.8*len(df)):]-df[["attendance_pct","internal1","internal2","assignment","lab","study_hours","cgpa"]].to_numpy(float)[:int(.8*len(df))].mean(axis=0))/np.where(df[["attendance_pct","internal1","internal2","assignment","lab","study_hours","cgpa"]].to_numpy(float)[:int(.8*len(df))].std(axis=0)<1e-12,1.0,df[["attendance_pct","internal1","internal2","assignment","lab","study_hours","cgpa"]].to_numpy(float)[:int(.8*len(df))].std(axis=0))])@reference,0,100),atol=1e-6) else "FAIL")
