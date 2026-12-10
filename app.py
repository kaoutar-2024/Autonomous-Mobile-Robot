import streamlit as st
import numpy as np
from model import frames, visited_count
st.title("Virtual Grid Visualization")
positions=frames()
i=st.slider("Recorded frame",0,len(positions)-1,0)
grid=np.zeros((5,5),dtype=np.uint8)
for x,y in positions[:i+1]:
    grid[y,x]=150
x,y=positions[i]
grid[y,x]=255
st.image(grid,clamp=True,width=300)
st.metric("Visited cells",visited_count(positions[:i+1]))
