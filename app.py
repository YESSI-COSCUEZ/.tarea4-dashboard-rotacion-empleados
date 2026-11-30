import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from scipy import stats

st.set_page_config(page_title="Rotación laboral | IBM HR Analytics", layout="wide")
sns.set_theme(style="whitegrid")

@st.cache_data
def cargar_datos():
    return pd.read_csv("WA_Fn-UseC_-HR-Employee-Attrition.csv")

df = cargar_datos()

st.title("Análisis de rotación y características laborales")
st.caption("IBM HR Analytics Employee Attrition & Performance | Resultados del EDA de la Tarea 3")

with st.sidebar:
    st.header("Filtros de consulta")
    departamentos = sorted(df["Department"].dropna().unique().tolist())
    seleccion_departamentos = st.multiselect(
        "Departamento", departamentos, default=departamentos
    )
    edad_min = int(df["Age"].min())
    edad_max = int(df["Age"].max())
    rango_edad = st.slider(
        "Rango de edad", min_value=edad_min, max_value=edad_max,
        value=(edad_min, edad_max)
    )

df_filtrado = df[
    df["Department"].isin(seleccion_departamentos)
    & df["Age"].between(rango_edad[0], rango_edad[1])
].copy()

st.subheader("Exploración de los datos")
if df_filtrado.empty:
    st.warning("No hay registros para los filtros seleccionados.")
    st.stop()

col1, col2, col3 = st.columns(3)
col1.metric("Empleados en la selección", f"{len(df_filtrado):,}")
col2.metric("Ingreso mensual promedio", f"${df_filtrado['MonthlyIncome'].mean():,.0f}")
col3.metric("Variación del ingreso (desv. estándar)", f"${df_filtrado['MonthlyIncome'].std():,.0f}")

st.dataframe(
    df_filtrado[["Age", "Department", "JobRole", "MonthlyIncome",
                 "TotalWorkingYears", "Attrition"]].reset_index(drop=True),
    use_container_width=True
)

st.subheader("Visualizaciones")
c1, c2 = st.columns(2)
with c1:
    fig, ax = plt.subplots(figsize=(7, 4))
    orden = df_filtrado["Department"].value_counts().index
    sns.countplot(data=df_filtrado, x="Department", order=orden, ax=ax)
    ax.set_title("Cantidad de empleados por departamento")
    ax.set_xlabel("Departamento")
    ax.set_ylabel("Número de empleados")
    ax.tick_params(axis="x", rotation=15)
    st.pyplot(fig)
    plt.close(fig)

with c2:
    rotacion = (
        df_filtrado["Attrition"].value_counts(normalize=True)
        .reindex(["No", "Yes"], fill_value=0) * 100
    )
    fig, ax = plt.subplots(figsize=(7, 4))
    sns.barplot(x=rotacion.index, y=rotacion.values, ax=ax)
    ax.set_title("Porcentaje de empleados que permanecen o se retiran")
    ax.set_xlabel("Situación laboral")
    ax.set_ylabel("Porcentaje (%)")
    st.pyplot(fig)
    plt.close(fig)

fig, ax = plt.subplots(figsize=(9, 4))
sns.scatterplot(
    data=df_filtrado, x="TotalWorkingYears", y="MonthlyIncome",
    hue="Attrition", alpha=0.7, ax=ax
)
ax.set_title("Ingreso mensual según años de experiencia laboral")
ax.set_xlabel("Años de experiencia laboral")
ax.set_ylabel("Ingreso mensual")
st.pyplot(fig)
plt.close(fig)

st.subheader("Validación estadística")
grupo_frecuente = df.loc[
    df["BusinessTravel"].eq("Travel_Frequently"), "MonthlyIncome"
].dropna()
grupo_raro = df.loc[
    df["BusinessTravel"].eq("Travel_Rarely"), "MonthlyIncome"
].dropna()
t_stat, p_val = stats.ttest_ind(grupo_frecuente, grupo_raro, equal_var=False)
st.write(
    f"En la Tarea 3 se comparó el ingreso mensual promedio de quienes viajan "
    f"frecuentemente y quienes viajan raramente. El valor p obtenido es "
    f"**{p_val:.5f}**. "
    + (
        "Con el criterio de 0,05, no se observa evidencia estadística suficiente "
        "para afirmar que los promedios sean diferentes."
        if p_val >= 0.05 else
        "Con el criterio de 0,05, se observa evidencia estadística de una diferencia "
        "entre los promedios."
    )
)
st.caption("Esta prueba compara ingresos entre grupos de frecuencia de viaje; no prueba las causas de la rotación.")

st.subheader("Hallazgos y recomendaciones")
st.markdown("""
**¿Qué se analizó?** Se exploraron registros de empleados con información sobre edad,
departamento, experiencia, ingreso mensual y situación de rotación.

**¿Qué se encontró?** Los resultados descriptivos permiten observar diferencias en la
rotación entre grupos y departamentos, así como una asociación positiva entre el nivel
del cargo y el ingreso mensual.

**¿Qué significa?** Estos patrones ayudan a identificar grupos que merecen una revisión
más detallada, pero no demuestran por sí solos por qué una persona decide retirarse.

**¿Qué se recomienda?** Profundizar en las condiciones laborales, oportunidades de
desarrollo, satisfacción y políticas de retención, antes de definir acciones para cada
grupo. Las decisiones deben contrastarse con información interna y actualizada.
""")
st.caption("Fuente: IBM HR Analytics Employee Attrition & Performance. Análisis académico realizado para la Tarea 4.")
