"""Interactive companion. All calculations use local data."""
import pandas as pd
import streamlit as st
import study

HEAD = ['Merchant · cap', 'Repeat payments', 'Groups', 'Small payments', 'All payments', 'Repeat share %']
st.set_page_config(page_title='Transaction review queue',layout="wide")
st.title('Transaction review queue')
st.write('Rank merchant IDs by repeated low-value payments and compare how changing the screening threshold affects review volume.')


@st.cache_data
def load():
    return pd.DataFrame(study.analyze(),columns=HEAD)


results=load()
cap=st.selectbox("Payment size below USD",[2,5,10],index=1)
minimum=st.slider("Minimum repeated payments per merchant",0,6,2)
table=results[results.iloc[:,0].str.endswith('$'+str(cap))]
table=table[table['Repeat payments']>=minimum].sort_values('Repeat payments',ascending=False)
st.metric("Merchants in queue",len(table))
if len(table):
    st.bar_chart(table.head(20).set_index(HEAD[0])[['Small payments','Repeat payments']])
else:
    st.info("No merchants meet both conditions. Lower the minimum or raise the cap.")

st.dataframe(table,hide_index=True)
st.download_button("Download selection",table.to_csv(index=False),"selection.csv","text/csv")
st.subheader("Method")
st.write('Count low-value payments made on the same card at the same merchant on the same calendar month. Only groups with at least two qualifying payments count as repeats. Merchant size affects the count. Flags are review prompts and do not establish fraud.')
st.caption('The original transaction CSV. The public report contains merchant aggregates only.')
