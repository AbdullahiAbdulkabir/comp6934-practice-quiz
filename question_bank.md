# COMP 6934 drill bank


## L1 Introduction

**1.** According to the learning goals presented in Lecture 1, students will build standard visualizations in Python/Jupyter by matching the chart type to what?

- A) The data type
- B) The plotting library
- C) The screen size
- D) The colour palette

**2.** Which of these libraries appear on the Lecture 1 'Learning Goals' slide as tools used in this course? Select all that apply.  *(select all that apply)*

- A) d3.js
- B) seaborn
- C) plotly
- D) bokeh
- E) matplotlib
- F) pandas

**3.** A Lecture 1 figure titled 'Age and Sex Distribution' places one marker per study participant along a single horizontal Age axis (red circles and blue plus signs), with no variable on the vertical axis. What did the lecturer call this chart?

- A) A histogram
- B) A stacked bar plot
- C) A 1D scatter plot
- D) A line plot

**4.** The Lecture 1 scatter plots have a y-axis labelled 'Coefficient of Variation (%)'. How did the lecturer define the coefficient of variation (CV)?

- A) (value − mean) / standard deviation
- B) (standard deviation / mean) × 100
- C) (maximum − minimum) / mean × 100
- D) (mean / standard deviation) × 100

**5.** In the Lecture 1 precision study, 30 individuals were each scanned 3 to 6 times with low-dose CT in a single day, and the coefficient of variation (CV) of each tissue volume was computed per individual. What does a small CV for a tissue indicate?

- A) The tissue volume is strongly correlated with the participant's age
- B) The tissue has a small volume compared with the other tissues measured
- C) The tissue volume changed a great deal between the repeated scans
- D) The repeated measurements of that tissue agreed closely relative to their mean

**6.** A Lecture 1 figure titled 'ALLSKM_NOARMS - Volume CV vs. Baseline Volume' shows blue and red x markers, a legend with 'M - Volume CV' and 'F - Volume CV', an x-axis of baseline volume (cm³) and a y-axis of coefficient of variation (%). Which statements about this figure are correct? Select all that apply.  *(select all that apply)*

- A) The x-axis shows the time at which each scan was taken
- B) Marker colour separates male and female participants
- C) It is a 2D scatter plot of two quantitative variables
- D) The y-axis expresses variability as a percentage of the mean
- E) The points are joined by a line to show a trend over time

**7.** In the Lecture 1 precision-study scatter plots, the y-axis (CV, %) reaches about 2% for subcutaneous adipose tissue (SAT), about 8% for visceral adipose tissue (VAT) and about 11% for intermuscular adipose tissue (IMAT). What did the lecturer note about this comparison?

- A) SAT is the least repeatable of the three tissue measurements
- B) The CV is higher for IMAT, so its volume is measured less repeatably
- C) All three tissues are measured with about the same precision
- D) IMAT has the largest baseline volume of the three tissue types

**8.** A Lecture 1 scatter plot shows whole-body muscle volume (y) against the muscle cross-sectional area of a single 2D slice at the middle of the L3 vertebra (x). A grey straight line labelled 'Global Regression', with the equation y = 135.06x + 2370.54, runs through the cloud of points. What does this line represent?

- A) A moving average of muscle volume over the period of the study
- B) The mean whole-body muscle volume of all of the participants
- C) A line that joins the repeat scans of one single participant
- D) A linear fit to all the points, summarising how volume rises with area

**9.** In Lecture 1, the percent change in volume from baseline of eleven tissue types was shown for one patient at five ordered timepoints (baseline, 3 months, 6 months, 1 year, 2 years). Which chart type did the lecture use for this, and why does it fit?

- A) Heatmaps, because colour is the most precise way to read a change in value
- B) Line plots, because each tissue's trend across ordered timepoints is the message
- C) Scatter plots, because the timepoints on the x-axis have no meaningful order
- D) Bar plots, because the tissue types are categories that need to be ranked

**10.** A Lecture 1 line chart is titled 'Percent change in volume over time of multiple tissue types'. Its y-axis is 'Percent change in volume from baseline', its x-axis is timepoints 1 to 5, and each coloured line carries a text label such as 'SAT' or 'Liver' in the same colour. Which statements are correct? Select all that apply.  *(select all that apply)*

- A) The coloured text labels identify each line directly on the chart
- B) Every line starts at 0% at timepoint 1 because change is measured from baseline
- C) The y-axis shows each tissue's absolute volume in cm³
- D) A line that stays below the 0% line shows a tissue that lost volume
- E) The timepoints could be reordered freely without changing the message

**11.** In a Lecture 1 figure, the x-axis is a score binned from 0 to 1, the y-axis is 'Fraction of images', and within each bin the coloured segments for five diagnostic groups are placed on top of one another. What did the lecturer call this chart?

- A) A stacked histogram
- B) A diverging bar plot
- C) A correlation plot
- D) A heatmap

**12.** Beside a Lecture 1 chart showing the fraction of images in each score bin for two groups, the lecturer wrote 'HISTOGRAM ≡ ...'. Which basic plot type completed the note?

- A) Heatmap
- B) Scatter plot
- C) Bar plot
- D) Line plot

**13.** A Lecture 1 figure is a grid whose rows are age ranges (55-60 up to 90-95) and whose columns are diagnostic groups. Each cell is filled with a colour taken from a colourbar running from 0 to 1 and has a number printed in it; adding the numbers down a column gives that group's size. Which statements are correct? Select all that apply.  *(select all that apply)*

- A) Cell colour encodes the value of the measure, such as a score or accuracy
- B) A blank white cell means the measure there is exactly zero
- C) The lecturer identified this chart type as a heatmap
- D) The printed number is the count of images that fall in that cell
- E) Cell area encodes the number of images that fall in that cell

**14.** The Lecture 1 'Z-scape' figure is a large heatmap with brain regions of interest (ROIs) listed down the left side, patients arranged along the horizontal axis in diagnostic groups (sNC, uNC, sMCI, ...), and a colourbar from -5 to 5. Which statements are correct? Select all that apply.  *(select all that apply)*

- A) Colour shows the number of patients in each group
- B) Each column is one patient
- C) Each row is one brain region (ROI)
- D) Colour shows a z-score on a scale from -5 to 5
- E) Each cell's size shows the volume of the region

**15.** Lecture 1 showed several 'correlation plots': scatter plots with a fitted line, each annotated with a correlation coefficient r. Four of the values were r = 0.0771, r = 0.1300, r = 0.2526 and r = 0.3005. Which did the lecturer mark as the best correlation, and why?

- A) r = 0.3005, because it is the largest r
- B) r = 0.0771, because it is the smallest r
- C) r = 0.1300, because it has the most points
- D) r = 0.2526, because its line is the longest

**16.** According to the project requirements shown in Lecture 1, which statements describe what the plots in the final report must do? Select all that apply.  *(select all that apply)*

- A) Each plot must support a specific point, investigation or inference
- B) Together the plots must cover at least five distinct plot types
- C) All plots must be of one type so that the report is consistent
- D) Plots may be added purely for decoration if they look polished
- E) Each plot needs a caption or accompanying text saying what it shows and supports

**17.** Lecture 1 grouped the questions a clinician asks of medical images into diagnosis, prognosis, treatment planning and monitoring. Under which heading did 'is the patient improving or worsening, and at what rate?' fall?

- A) Treatment planning
- B) Monitoring
- C) Prognosis
- D) Diagnosis

**18.** Which textbook is listed on the Lecture 1 course-materials slide?

- A) Tamara Munzner, Visualization Analysis and Design
- B) Claus Wilke, Fundamentals of Data Visualization: A Primer
- C) Edward Tufte, The Visual Display of Quantitative Information
- D) Andy Kirk, Data Visualisation: A Handbook for Data Driven Design

**19.** Which of the following chart types did the lecturer name while annotating the research figures in Lecture 1? Select all that apply.  *(select all that apply)*

- A) Line plots
- B) Pie charts
- C) Treemaps
- D) Stacked histogram
- E) 2D scatter plot
- F) Heatmaps

**20.** A Lecture 1 slide shows four line-chart panels, one per patient, each plotting percent change in volume for the same tissue types. The y-axes run from about -60% to 160%, -50% to 250%, -20% to 80% and -100% to 350%. Which statements are correct? Select all that apply.  *(select all that apply)*

- A) Each panel repeats the same chart design for a different patient
- B) Line heights cannot be compared directly across panels because the y-ranges differ
- C) Within one panel, the tissues can be compared with each other on a common scale
- D) The same height on the page means the same percent change in every panel


## L2 Matplotlib

**21.** Which import follows the convention that the Lecture 2 notebook says should be adopted for Matplotlib's plotting submodule?

- A) from matplotlib import plot as plt
- B) import matplotlib.plotting as plt
- C) import matplotlib as plt
- D) import matplotlib.pyplot as plt

**22.** How does Lecture 2 describe Matplotlib's functional API?

- A) The modern way of plotting: methods called on Figure and Axes objects
- B) A separate add-on library that has to be installed next to Matplotlib
- C) The legacy way of plotting: a set of global functions such as plt.plot()
- D) An interface that is used only for saving finished figures to a file

**23.** The Lecture 2 slide comparing the two APIs shows plt.plot(...), plt.title(...) and plt.xlabel(...) as a chain of global functions. What do these calls act on?

- A) A brand-new Figure that every single call creates afresh
- B) A hidden Figure and Axes that Matplotlib manages for you
- C) The DataFrame itself, which stores the plot as a column
- D) A Figure object that you must pass in as the first argument

**24.** Which statements about Matplotlib's object-oriented API match Lecture 2? Select all that apply.  *(select all that apply)*

- A) Most functional plotting functions are mirrored one-to-one by object methods
- B) You explicitly create the Figure and Axes objects yourself
- C) It is described as the legacy interface kept for old code
- D) It has all the same capability as the functional interface
- E) It can draw only one Axes in each Figure

**25.** Which statements about Figure and Axes match the Lecture 2 'anatomy of a Matplotlib plot' slide and notebook? Select all that apply.  *(select all that apply)*

- A) An Axes holds the elements of one plot
- B) A Figure exists only when the object-oriented API is used
- C) One Figure can contain multiple Axes
- D) One Axes can contain multiple Figures
- E) The Figure is a container for everything in the image

**26.** According to the Lecture 2 notebook, what figure size does Matplotlib use by default?

- A) 4.8 inches wide by 6.4 inches high
- B) 8 inches wide by 6 inches high
- C) 6 inches wide by 4 inches high
- D) 6.4 inches wide by 4.8 inches high

**27.** What does the figsize argument do in this snippet?

```python
plt.figure(figsize=(6,3))
plt.plot(df['views'], df['likes'])
```

- A) Sets the figure to 6 by 3 centimetres on the page
- B) Sets the figure to 6 inches wide and 3 inches high
- C) Creates a grid of 6 rows and 3 columns of Axes
- D) Sets the figure to 6 inches high and 3 inches wide

**28.** According to the Lecture 2 notebook, which factors should guide the choice of figure size? Select all that apply.  *(select all that apply)*

- A) The medium the image is designed for and where users will view it
- B) Whether the data or plot type works better at a particular aspect ratio
- C) Other elements around the image, such as text, that it must fit with
- D) The version of Python that is used to run the notebook
- E) The number of rows in the DataFrame that is being plotted

**29.** The Lecture 2 notebook gives examples of how the display medium affects the shape of a figure. Which pairing matches those examples?

- A) Social media: square only; PowerPoint: square only
- B) Social media: portrait (tall); PowerPoint: widescreen (landscape)
- C) Social media: any shape at all; PowerPoint: portrait (tall)
- D) Social media: widescreen (landscape); PowerPoint: portrait (tall)

**30.** Which statements about this snippet are correct? Select all that apply.  *(select all that apply)*

```python
fig = plt.figure(figsize=(6,4))
ax1 = fig.add_axes([0, 0.5, 1, 0.5])
ax2 = fig.add_axes([0, 0, 1, 0.5])
```

- A) The list passed to add_axes() is [left, bottom, width, height]
- B) ax1 occupies the top half of the figure and ax2 the bottom half
- C) The four numbers are fractions of the figure's width and height
- D) The four numbers are measured in inches, like figsize
- E) ax1 and ax2 sit side by side, each taking half of the width

**31.** Where is the new Axes placed by this snippet?

```python
fig = plt.figure()
ax = fig.add_axes([0.0, 0.0, 1.0, 1.0])
```

- A) In the centre of the figure, at half of the figure's width and height
- B) Nowhere yet: add_axes() reserves a name and draws nothing until later
- C) At the bottom-left corner, filling 100% of the figure's width and height
- D) At the top-right corner, with a width and height of exactly one inch

**32.** Which pairs correctly match a functional-API call with its object-oriented counterpart as used in Lecture 2? Select all that apply.  *(select all that apply)*

- A) plt.savefig('p.pdf') and fig.savefig('p.pdf')
- B) plt.legend(loc='upper left') and ax.set_legend(loc='upper left')
- C) plt.plot(x, y) and ax.set_plot(x, y)
- D) plt.title('T') and ax.set_title('T')
- E) plt.xlim((0, 10)) and ax.set_xlim((0, 10))
- F) plt.xlabel('Views') and ax.set_xlabel('Views')

**33.** One line of this object-oriented snippet uses a functional-API name that does not exist on an Axes. Which line is it?

```python
fig, ax = plt.subplots()
ax.plot(df['views'], df['likes'], label='Likes')
ax.xlabel('Views')
ax.set_title('Trending Videos')
ax.legend(loc='upper left')
```

- A) ax.xlabel('Views')
- B) ax.plot(df['views'], df['likes'], label='Likes')
- C) ax.legend(loc='upper left')
- D) ax.set_title('Trending Videos')

**34.** Which object-oriented snippet reproduces this functional-API code on an Axes ax?

```python
plt.ylabel('Number')
plt.ylim((0, 650000))
```

- A) ax.set_label('Number') followed by ax.set_lim((0, 650000))
- B) fig.set_ylabel('Number') followed by fig.set_ylim((0, 650000))
- C) ax.ylabel('Number') followed by ax.ylim((0, 650000))
- D) ax.set_ylabel('Number') followed by ax.set_ylim((0, 650000))

**35.** What does this line create?

```python
fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(6,4))
```

- A) One Figure with two Axes stacked in two rows
- B) Two separate Figures, each holding a single Axes
- C) One Figure with two Axes side by side in one row
- D) One Figure with one Axes of twice the usual height

**36.** What does this snippet draw?

```python
fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(6,4))
ax1.plot(df['views'], df['likes'], color='red', linewidth=2, linestyle='dashed')
ax2.plot(df['views'], df['comment_count'], color='purple', linewidth=2, linestyle='dotted')
ax1.set_ylabel('Likes')
ax2.set_xlabel('Views')
ax2.set_ylabel('Comments')
```

- A) Two side-by-side panels: red likes points on the left and purple comment points on the right
- B) One panel that contains both a dashed red likes line and a dotted purple comments line
- C) Two stacked panels: a dashed red likes line on top and a dotted purple comments line below
- D) Two stacked panels: a dotted purple comments line on top and a dashed red likes line below

**37.** Which of these are benefits of the object-oriented approach given in Lecture 2? Select all that apply.  *(select all that apply)*

- A) A plot can be built up over several notebook cells because fig and ax are variables
- B) It renders figures noticeably faster than the functional interface
- C) Figures and Axes can be passed to and returned from functions for reusable code
- D) The objects persist in the notebook's memory when they are held in variables
- E) It offers plot types that the functional interface cannot draw

**38.** Which benefit of the object-oriented API does this function illustrate, according to Lecture 2?

```python
def create_my_plot(df, color):
    fig = plt.Figure(figsize=(6,4))
    ax = fig.add_axes([0, 0, 1, 1])
    ax.plot(df['views'], df['likes'], color=color)
    ax.set_xlabel('Views')
    return fig, ax

fig, ax = create_my_plot(df, color='red')
```

- A) Objects are drawn faster than plots made with the global plt functions
- B) Objects let a single Axes be shared between two different Figures
- C) Objects can be passed around, so plotting code becomes reusable and modular
- D) Objects remove the need to give lines a colour, width or line style

**39.** In a Jupyter notebook, cell 1 runs plt.plot(df['views'], df['likes']), cell 2 runs plt.xlabel('Views') and plt.ylabel('Likes'), and cell 3 runs plt.title('Trending Videos'). According to Lecture 2, what happens?

- A) Matplotlib raises an error in cell 2 because plt.xlabel() needs a Figure as an argument
- B) The three cells are merged into one finished figure at the moment the notebook is saved
- C) The plot from cell 1 does not gain the labels or title; each cell's changes are lost outside it
- D) The plot from cell 1 is redrawn after each cell with the new labels and title added to it

**40.** Which statements about plt.gcf() and plt.gca() match Lecture 2? Select all that apply.  *(select all that apply)*

- A) They are the only way to create Figure and Axes objects
- B) plt.gca() returns the current Axes used by the functional API
- C) plt.gca() returns the list of Line2D objects on the plot
- D) They retrieve the plot only when called in the same cell as the plotting calls
- E) plt.gcf() returns the current Figure used by the functional API

**41.** Which statements about fig.tight_layout() match the Lecture 2 notebook? Select all that apply.  *(select all that apply)*

- A) It writes the figure to a file with tight margins
- B) It readjusts the size and position of Axes so their content fits inside the Figure
- C) It changes figsize to the smallest size that fits the data
- D) Axes added with fig.add_axes() are not moved; Matplotlib only issues a warning
- E) Axes created with plt.subplots() can be repositioned by it

**42.** A Figure has one Axes added with fig.add_axes([0, 0, 1, 1]). In Jupyter the axis labels and title are visible, but they are missing from the PDF written by fig.savefig('my_plot.pdf'). What explanation does Lecture 2 give?

- A) The savefig() method never writes text elements unless a text option is switched on
- B) The PDF format cannot store Matplotlib axis labels, tick labels or plot titles
- C) The Axes box fills the whole canvas, so the labels lie outside the area that is saved
- D) The labels were set with the functional API and were lost when the cell ended

**43.** Which line saves the Figure created here to a PDF using the object-oriented API, as in Lecture 2?

```python
fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(6,4))
ax1.plot(df['views'], df['likes'])
ax2.plot(df['views'], df['comment_count'])
```

- A) plt.subplots('my_plot.pdf')
- B) fig.save('my_plot.pdf')
- C) ax1.savefig('my_plot.pdf')
- D) fig.savefig('my_plot.pdf')

**44.** According to the Lecture 2 notebook, how are an Axes' tick marks represented when you call get_xticks() and get_xticklabels()?

- A) As a dictionary that maps each label string to a colour
- B) As a Line2D object, the same type used for plotted lines
- C) As lists of tick locations (floats) and tick labels (strings)
- D) As one Tick object that owns both the positions and the text

**45.** The x-axis shows views running up to about 20 million. What is the effect of these four lines?

```python
new_xticks = [0, 0.5e7, 1e7, 1.5e7, 2e7]
new_xticklabels = ['0', '5M', '10M', '15M', '20M']
ax.set_xticks(new_xticks)
ax.set_xticklabels(new_xticklabels)
```

- A) Ticks sit at the five listed positions and show the short labels '0' to '20M'
- B) The limits of the x-axis are changed so that it runs from 0 to 20
- C) The view counts are divided by one million before the line is redrawn
- D) Five vertical lines are drawn on the plot at the listed x positions

**46.** The y-axis of ax1 shows likes up to about 600,000. Which pair of lines makes the y-axis read '0', '200K', '400K', '600K', as in the Lecture 2 summary plot?

- A) ax1.get_yticks([0, 200000, 400000, 600000]) then ax1.get_yticklabels(['0', '200K', '400K', '600K'])
- B) ax1.set_ylim([0, 200000, 400000, 600000]) then ax1.set_ylabel(['0', '200K', '400K', '600K'])
- C) ax1.set_yticks([0, 200000, 400000, 600000]) then ax1.set_yticklabels(['0', '200K', '400K', '600K'])
- D) ax1.set_yticklabels([0, 200000, 400000, 600000]) then ax1.set_yticks(['0', '200K', '400K', '600K'])

**47.** Which keyword arguments did the Lecture 2 notebook pass to plot() to style or label a line? Select all that apply.  *(select all that apply)*

- A) linestyle=
- B) linewidth=
- C) s=
- D) label=
- E) color=

**48.** Which call draws likes against views as a thick, dotted, purple line?

- A) plt.plot(df['views'], df['likes'], label='purple', linewidth=2, linestyle='solid')
- B) plt.plot(df['views'], df['likes'], color='purple', linewidth=2, linestyle='dotted')
- C) plt.plot(df['likes'], df['views'], color='purple', linewidth=2, linestyle='dotted')
- D) plt.plot(df['views'], df['likes'], color='purple', linewidth='dotted', linestyle=2)

**49.** Where does the text shown in the legend come from, and where is the legend drawn?

```python
plt.plot(df['views'], df['likes'], color='red', label='Likes')
plt.plot(df['views'], df['comment_count'], color='purple', label='Comments')
plt.legend(loc='upper left')
```

- A) From the color= of each plot() call; drawn in the upper-left corner
- B) From the text of plt.title(); drawn above the top of the plot
- C) From the label= of each plot() call; drawn in the upper-left corner
- D) From the column names of df; drawn underneath the x-axis

**50.** Both lines are run in the same notebook cell. What does the second call do?

```python
plt.plot(df['views'], df['likes'], color='red', linewidth=2, linestyle='dashed')
plt.plot(df['views'], df['comment_count'], color='purple', linewidth=2, linestyle='dotted')
```

- A) Opens a second figure below the first one
- B) Replaces the first line with the comments line
- C) Draws a second line on the same plot
- D) Raises an error until plt.figure() is called

**51.** What do the last two lines of this snippet do?

```python
plt.plot(df['views'], df['likes'], color='red', linewidth=2, linestyle='dashed')
plt.xlim((0, df['views'].max()))
plt.ylim((0, 650000))
```

- A) Remove every row of df whose views or likes fall outside the two ranges that are given
- B) Set the visible x-range from 0 to the largest view count and the y-range from 0 to 650,000
- C) Place exactly two tick marks on each axis, one at each end of the range given
- D) Set the figure's width to the largest view count and its height to 650,000 pixels

**52.** At the end of Lecture 2, what were given as the main pro and con of Matplotlib?

- A) Pro: it needs very little code. Con: it supports only simple line plots
- B) Pro: everything can be customised. Con: customising can take a lot of manual effort
- C) Pro: it is interactive by default. Con: it cannot save static image files
- D) Pro: plots look polished by default. Con: only a few elements can be changed

**53.** Lecture 2 showed a map of the Python plotting-library landscape with handwritten notes. Which statements match it? Select all that apply.  *(select all that apply)*

- A) pandas was noted as the tool for structured/tabular data manipulation
- B) Matplotlib was shown as being built on top of plotly
- C) scikit-plot was noted as a library for geographic maps
- D) The OpenGL family of libraries was labelled as low-level graphics
- E) Many high-level libraries, seaborn among them, are built on Matplotlib

**54.** On the Lecture 2 slide introducing Matplotlib, what does the 'Mat' part of the name point to?

- A) Its mathematical typesetting
- B) Its material-design themes
- C) Its matrix-only data model
- D) Its MATLAB-style API

**55.** Which elements were labelled on the Lecture 2 'anatomy of a plot' slide (a line chart titled 'Student Interest Through the Term')? Select all that apply.  *(select all that apply)*

- A) x-axis and y-axis labels
- B) x-axis and y-axis ticks
- C) Title
- D) Legend
- E) Annotation arrow
- F) Colourbar

**56.** What does the Lecture 2 summary recommend for creating new Figure objects, and why?

- A) plt.figure() with add_axes(), because explicit positions always save correctly
- B) plt.gcf(), because it reuses the hidden Figure that the functional API makes
- C) plt.subplots(), because it also creates Axes that Matplotlib can position more easily
- D) plt.plot(), because a Figure is then created only at the moment it is needed

**57.** According to the Lecture 2 summary, when is the functional API a reasonable choice?

- A) For tossing up a quick plot during initial data exploration
- B) For complex figures made of several customised panels
- C) For plots that are passed between several functions
- D) For plots that are built up over many notebook cells

**58.** Which statements about the figure produced by this snippet are correct? Select all that apply.  *(select all that apply)*

```python
fig, ax = plt.subplots(1, 1, figsize=(6,4))
ax.plot(df['views'], df['likes'], label='Likes')
ax.plot(df['views'], df['comment_count'], label='Comments')
ax.set_xlabel('Views')
ax.legend(loc='upper left')
fig.tight_layout()
fig.savefig('my_plot.pdf')
```

- A) Two Axes are created, one for each line
- B) The y-axis carries the label 'Likes'
- C) A single Axes holds two lines
- D) The figure is written to a PDF file
- E) A legend in the upper-left corner lists 'Likes' and 'Comments'

**59.** Which of these lines use Matplotlib's object-oriented API, i.e. call a method on a Figure or Axes object held in a variable? Select all that apply.  *(select all that apply)*

- A) plt.ylim((0, 650000))
- B) plt.xlabel('Views')
- C) ax.set_xlabel('Views')
- D) plt.legend(loc='upper left')
- E) fig.savefig('my_plot.pdf')
- F) ax.set_xticks(new_xticks)

**60.** All four lines are run in the same notebook cell. Which statements are correct? Select all that apply.  *(select all that apply)*

```python
plt.plot(df['views'], df['likes'])
fig = plt.gcf()
ax = plt.gca()
ax.set_xlabel('Views')
```

- A) ax.set_xlabel('Views') labels the x-axis of that same plot
- B) The same retrieval works if gcf() and gca() are run in a later cell
- C) ax is the Axes that contains the plotted line
- D) plt.gca() adds a second, empty Axes to the figure
- E) fig is the Figure that plt.plot() drew on

**61.** ax1 already shows a line plot. Which statements about these two calls match the Lecture 2 notebook? Select all that apply.  *(select all that apply)*

```python
ax1_xticks = ax1.get_xticks()
ax1_xticklabels = ax1.get_xticklabels()
```

- A) Both calls return the Line2D objects of the plot
- B) get_xticks() returns the tick locations as numbers
- C) get_xticklabels() returns the labels shown at the ticks
- D) Neither call changes how the plot looks
- E) get_xticks() resets the ticks to their default positions


## L3 Line, scatter and bar plots

**62.** According to Lecture 3, which pairing of plot type and purpose is correct?

- A) Line: relationships; Scatter: comparison between items; Bar: trends
- B) Line: trends; Scatter: comparison between items; Bar: relationships
- C) Line: trends; Scatter: relationships; Bar: comparison between items
- D) Line: comparison between items; Scatter: trends; Bar: relationships

**63.** Why does Lecture 3 single out line, scatter and bar plots?

- A) They are the only plot types that can be used with categorical data
- B) Many other plots derive from them and they cover most visualization needs
- C) They are the only three plot types that Matplotlib is able to draw
- D) They are the only plot types that never need axis labels or legends

**64.** Which statements about line plots match the Lecture 3 slides? Select all that apply.  *(select all that apply)*

- A) The x variable needs to have a meaningful order
- B) The x variable may be an unordered set of categories
- C) Colours or linestyles can distinguish multiple lines
- D) They show the trend of y with regard to x
- E) Points are sometimes joined with curved lines

**65.** Which statements about scatter plots match the Lecture 3 slides? Select all that apply.  *(select all that apply)*

- A) The length of a bar encodes each value
- B) Consecutive points are joined to show the trend
- C) Colours or marker styles can distinguish categories or groups
- D) The x variable need not be ordered
- E) They show the relationship between x and y

**66.** On a Lecture 3 slide the same straight line from (1, 1) to (5, 5) is drawn three times: in a tall, narrow frame, in a square frame and in a wide frame. Which statements are correct? Select all that apply.  *(select all that apply)*

- A) In the narrow frame the slope appears steeper
- B) Changing the aspect ratio changes the plotted data values
- C) In the wide frame the slope appears flatter
- D) The plotted data are identical in all three frames

**67.** A Financial Times line chart shown in Lecture 3 is titled 'Alastair Cook towers above all other English test batsmen'. It plots cumulative runs by date for all English batsmen: a few players are drawn as thick coloured lines with their names beside them, and the rest as thin grey lines. Which statements are correct? Select all that apply.  *(select all that apply)*

- A) The grey lines give context while attention stays on the highlighted players
- B) The highlighted lines are labelled directly on the chart
- C) The date axis has no meaningful order, so a line plot is a poor choice
- D) A player's line can fall as well as rise because runs are cumulative
- E) The title states the message that the chart visually supports

**68.** A line chart from The Economist shown in Lecture 3 plots Antarctic sea-ice extent through the year in 'standard deviations relative to 1991-2020'. Earlier years are faint lines clustered around 0, and the highlighted 2023 line falls to about -6 in July. Which statements are correct? Select all that apply.  *(select all that apply)*

- A) At its lowest, 2023 was about 6 percent below the 1991-2020 mean
- B) The y-axis is a z-score: how many standard deviations a value lies from the mean
- C) Data from 1991-2020 were used to compute the mean and standard deviation
- D) At its lowest, 2023 was about 6 standard deviations below the 1991-2020 mean
- E) The faint lines show other regions of the world in the year 2023

**69.** In Lecture 3 the lecturer annotated the sea-ice chart with the formula for a z-score. Which is it?

- A) z = (x − σ) / μ
- B) z = (μ − σ) / x
- C) z = (x − μ) / σ
- D) z = σ / μ × 100

**70.** The Lecture 3 sea-ice slide includes a Gaussian (normal) curve. Roughly what share of values lies within ±2 standard deviations of the mean?

- A) 95.45%
- B) 68.27%
- C) 99.73%
- D) 50.00%

**71.** This code appears on a Lecture 3 slide. What does it draw?

```python
fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(6,4))
ax1.plot(df['views'], df['likes'], label="Likes", color='red', linewidth=2, linestyle='solid')
ax2.plot(df['views'], df['comment_count'], label="Comments", color='purple', linewidth=2, linestyle='dashed')
```

- A) One panel in which a solid red line of likes and a dashed purple line of comments overlap
- B) Two side-by-side panels: a dashed red line of likes and a solid purple line of comments
- C) Two stacked panels: a solid red line of likes on top and a dashed purple line of comments below
- D) Two stacked panels: red circles for likes on top and purple squares for comments below

**72.** Which Axes methods does Lecture 3 use for line plots, scatter plots, vertical bar plots and horizontal bar plots, in that order?

- A) .line(), .scatter(), .bar(), .hbar()
- B) .plot(), .scatter(), .bar(), .barh()
- C) .plot(), .points(), .barv(), .barh()
- D) .line(), .dots(), .vbar(), .bar()

**73.** An NPR scatter plot shown in Lecture 3 has the average income of the top 1% on the x-axis and the average income of the bottom 90% on the y-axis. Each point is one year, labelled with that year. From the 1930s to the 1970s the points climb almost straight up; after 1980 they run almost straight to the right. Which statements are correct? Select all that apply.  *(select all that apply)*

- A) In the horizontal stretch, mainly the top 1% saw their incomes rise
- B) Time is on neither axis; it is carried by the labels on the points
- C) In the vertical stretch, mainly the bottom 90% saw their incomes rise
- D) The horizontal stretch shows the incomes of both groups falling
- E) The x-axis of this scatter plot shows the calendar year

**74.** A Washington Post scatter plot shown in Lecture 3 has 'percentage of healthy years' on the x-axis and life expectancy on the y-axis. Points are coloured by continent according to a legend, and short text notes point at the United States, China and Haiti. Which statements are correct? Select all that apply.  *(select all that apply)*

- A) Points are connected in order of life expectancy
- B) Annotations draw attention to individual points such as an outlier
- C) Colour encodes a categorical grouping of the points
- D) Each point is a country
- E) Colour encodes life expectancy on a continuous scale

**75.** Lecture 3 showed a scatter plot of Old Faithful geyser eruptions: eruption duration in minutes on the x-axis and waiting time between eruptions on the y-axis. The points form two separate clouds, one at short durations and short waits, one at long durations and long waits. Which statements are correct? Select all that apply.  *(select all that apply)*

- A) Longer eruptions tend to go with longer waiting times
- B) The lecturer noted that the dependent variable is placed on y
- C) The plot is invalid because the x-values are not sorted
- D) Each point represents a different geyser
- E) The eruptions fall into two clusters

**76.** df_videocounts is sorted so that the channels with the most trending videos come first. What does this snippet draw?

```python
top_channels = df_videocounts['channel_title'].head(4)
fig, ax = plt.subplots()
ax.scatter(df[df.channel_title.isin(top_channels)].views,
           df[df.channel_title.isin(top_channels)].comment_count)
ax.set_xlabel('Views')
ax.set_ylabel('Comments')
```

- A) Four separate line plots of views against comments, one for each of the top channels
- B) A bar plot that shows the number of trending videos for each of the four top channels
- C) A scatter of every channel's videos in which the four top channels are highlighted
- D) One scatter of views against comments for the four top channels' videos, all in one colour

**77.** No colour is specified in this snippet. How do the three groups of points appear?

```python
fig, ax = plt.subplots()
ax.scatter(a.views, a.likes)
ax.scatter(b.views, b.likes)
ax.scatter(c.views, c.likes)
```

- A) Only the last group shows, since each call clears the Axes
- B) Each scatter() call is drawn in a different colour automatically
- C) Each scatter() call is drawn with a different marker shape
- D) All three groups share one colour and cannot be told apart

**78.** How do the two groups of points differ in the resulting plot?

```python
fig, ax = plt.subplots()
ax.scatter(a.views, a.likes, s=500, marker='o')
ax.scatter(b.views, b.likes, s=1, marker='s')
```

- A) Group a: large squares; group b: very small circles
- B) Group a: large circles; group b: very small squares
- C) Group a: 500 circles; group b: one single square
- D) Group a: opaque circles; group b: see-through squares

**79.** In Matplotlib's scatter(), what does passing a list of numbers to s= do, according to the Lecture 3 notebook?

- A) Sets the size of each point individually
- B) Sets the colour of each point individually
- C) Sets how many points are drawn in each row
- D) Sets the shape of each point individually

**80.** According to the Lecture 3 notebook, what shape are scatter() points by default, and which keyword changes it?

- A) Squares; changed with shape=
- B) Stars; changed with style=
- C) Circles; changed with s=
- D) Circles; changed with marker=

**81.** This snippet is meant to draw star-shaped points of size 50, but one line raises an error. Which line, and what is the fix?

```python
fig, ax = plt.subplots()
ax.scatter(d.views, d.likes, size=50, marker='*')
ax.set_xlabel('Views')
ax.set_ylabel('Likes')
```

- A) The scatter() line: '*' is not one of the valid marker codes
- B) The scatter() line: point size is set with s=50, not size=50
- C) The set_xlabel() line: it should be ax.xlabel('Views')
- D) The subplots() line: it must be given a number of rows

**82.** The plot appears, but nothing tells the reader which marker belongs to which channel. Which added line fixes this?

```python
fig, ax = plt.subplots()
ax.scatter(df[df.channel_title == 'NBA'].views,
           df[df.channel_title == 'NBA'].comment_count, marker='.', label='NBA')
ax.scatter(df[df.channel_title == 'FORMULA 1'].views,
           df[df.channel_title == 'FORMULA 1'].comment_count, marker='s', label='FORMULA 1')
```

- A) ax.legend()
- B) fig.tight_layout()
- C) ax.set_title('NBA', 'FORMULA 1')
- D) ax.set_xlabel('channel_title')

**83.** These two lines follow the scatter() calls in the Lecture 3 plot of views against comments. What do they do?

```python
ax.set_xlim((0, 1e7))
ax.set_ylim((0, 12000))
```

- A) Limit the visible x-range to 0 to 10 million views and the y-range to 0 to 12,000 comments
- B) Set the size of the figure to 10 million pixels wide and 12,000 pixels high on the screen
- C) Put tick marks on the two axes only at 0 and at the two upper values that are given
- D) Delete the rows of df that have more than 10 million views or more than 12,000 comments

**84.** The Lecture 3 notebook draws the same data twice on one Axes like this. What reason does it give?

```python
fig, ax = plt.subplots()
ax.scatter(d.views, d.likes)
ax.plot(d.views, d.likes)
```

- A) Drawing the data twice makes the colours darker and so easier to read
- B) The second call replaces the first one, so in the end only the line remains
- C) The line highlights the trend and the points highlight the underlying data
- D) The points drawn by scatter() stay invisible until plot() is called as well

**85.** A NASA chart shown in Lecture 3 plots the yearly temperature anomaly from 1880 to 2020 as pale grey circles, with a smooth thick black line running through them. What is the black line, according to the lecturer's note?

- A) The raw yearly values joined point to point
- B) A moving average that shows the trend
- C) The 1991-2020 mean that is used as a baseline
- D) A straight regression line through all years

**86.** In a bar plot, what represents each item's value, according to Lecture 3?

- A) The width (thickness) of the bar
- B) The height or length of the bar
- C) The position of the bar on the item axis
- D) The colour that the bar is filled with

**87.** What did Lecture 3 say about horizontal versus vertical bar plots?

- A) Horizontal bars can only be used to show percentages
- B) Horizontal bars are functionally the same as vertical ones
- C) Horizontal bars need a log scale on their value axis
- D) Vertical bars are required when the items are categories

**88.** top10_channels has a channel_title column and a video_id column holding each channel's number of unique trending videos. Which call draws a vertical bar plot with one bar per channel whose height is that number?

- A) ax.bar(top10_channels.video_id, top10_channels.channel_title)
- B) ax.bar(top10_channels.channel_title, top10_channels.video_id)
- C) ax.plot(top10_channels.channel_title, top10_channels.video_id)
- D) ax.barh(top10_channels.channel_title, top10_channels.video_id)

**89.** This snippet produces a vertical bar plot whose ten channel names overlap along the x-axis and are hard to read. Which fix does the Lecture 3 notebook apply?

```python
fig, ax = plt.subplots()
ax.bar(top10_channels.channel_title, top10_channels.video_id)
ax.set_title('Unique Number of Trending Videos')
```

- A) Replace ax.bar() with ax.barh() so the bars are horizontal
- B) Remove the channel names by calling ax.set_xticks([])
- C) Sort the channels alphabetically before plotting them
- D) Replace ax.bar() with ax.plot() so the names form a line

**90.** According to the Lecture 3 notebook, how do you get a bar plot ordered by value in Matplotlib?

- A) Pass the argument sort=True to ax.bar() or ax.barh()
- B) Call the method ax.sort_bars() once the bars are drawn
- C) Sort the data itself before plotting, e.g. with sort_values()
- D) Do nothing: Matplotlib always orders bars by their value

**91.** sort_values() sorts in ascending order by default. Where does the channel with the most videos appear in this horizontal bar plot?

```python
top10_channels = top10_channels.sort_values(by='video_id')
fig, ax = plt.subplots()
ax.barh(top10_channels.channel_title, top10_channels.video_id)
```

- A) At the top
- B) At the bottom
- C) In the middle
- D) At the far left

**92.** Two horizontal bar plots of the same data (days with a trending video, with values between about 155 and 182) appear side by side in Lecture 3. In the first, the value axis runs from 150 to 190 and the top bar looks several times longer than the bottom one. In the second, the axis starts at 0 and the bars look similar in length. Which is marked wrong, and why?

- A) The first, because its bars are not in alphabetical order
- B) The second, because the bars are too similar to rank
- C) The second, because starting at 0 hides the differences
- D) The first, because its value axis does not start from 0

**93.** Lecture 3 compares two versions of one horizontal bar plot of YouTube channels: one lists the channels alphabetically, the other from the largest value to the smallest. Which did the lecture prefer?

- A) Alphabetical ordering, since it implies no ranking
- B) Either ordering, since order carries no information
- C) Alphabetical ordering, since names are easy to find
- D) Quantitative ('ranked') ordering, sorted by value

**94.** Which of these are bar-plot practices recommended in Lecture 3 (slides or notebook)? Select all that apply.  *(select all that apply)*

- A) Start the value axis at zero
- B) Use horizontal bars when long category labels overlap
- C) Start the value axis just below the smallest bar
- D) Order the bars by value rather than alphabetically
- E) Join the tops of the bars with a line to show the trend

**95.** A chart shown in Lecture 3 has one horizontal bar per EU member state. Each bar is split into coloured segments for 'Not at all important', 'Not very important', 'Don't know', 'Fairly important' and 'Very important' that add up to 100%. The 'not important' segments extend to the left of a central 0% line and the 'important' segments to the right. Which statements are correct? Select all that apply.  *(select all that apply)*

- A) The lecturer called this a diverging and stacked bar plot
- B) The length of each bar encodes the population of the country
- C) The segments of one bar are placed end to end, not drawn as separate bars
- D) It is a histogram, because the x-axis is a percentage
- E) Segments left of the centre form the 'negative' side and the rest the 'positive' side

**96.** A hand-made horizontal bar chart in Lecture 3 shows the population using each plug type. The only reference on its value axis is one dashed line marked '1 billion people'. The bar for plug type C is about twice as long as the distance to that line. Roughly how many people use type C?

- A) About 1 billion
- B) About 2 billion
- C) About 0.5 billion
- D) About 4 billion

**97.** df has one row for each day a video was trending. Which statements about this Lecture 3 pipeline are correct? Select all that apply.  *(select all that apply)*

```python
df_videocounts = (df[['video_id', 'channel_title']]
                  .drop_duplicates()
                  .groupby('channel_title').count()
                  .reset_index()
                  .sort_values(by='video_id', ascending=False))
```

- A) reset_index() turns channel_title back into an ordinary column
- B) The channel with the fewest trending videos ends up in the first row
- C) After groupby().count(), video_id holds the number of videos per channel
- D) drop_duplicates() makes each video count once, however many days it trended
- E) The result has one row for every trending day in df

**98.** df has one row for each day a video was trending. What does this line give you?

```python
df['video_id'].value_counts()
```

- A) The number of different videos that are contained in the DataFrame
- B) The total number of views that each video had collected by its last day
- C) The number of trending videos that each channel has published
- D) The number of rows per video, i.e. how many days each one was trending

**99.** You have the average monthly temperature for three cities over the twelve months of one year and want to show how each city's temperature moves through the year. Following Lecture 3, which chart fits best?

- A) A single stacked bar for the year
- B) A line plot with one line per city
- C) A bar plot with one bar per city
- D) A scatter plot with one point per city

**100.** You have the height and weight of 200 students and want to see how the two measurements relate. Following Lecture 3, which chart fits best?

- A) A scatter plot of height against weight
- B) A bar plot with one bar for each student
- C) A line plot of weight in order of enrolment
- D) A stacked bar plot of height and weight

**101.** a, b, c and d are the rows of df for four different channels. Which statements about the result are correct? Select all that apply.  *(select all that apply)*

```python
fig, ax = plt.subplots()
ax.scatter(a.views, a.comment_count, marker='.', label='NBA')
ax.scatter(b.views, b.comment_count, marker='o', label='SPORTSNET')
ax.scatter(c.views, c.comment_count, marker='^', label='DAZN Canada')
ax.scatter(d.views, d.comment_count, marker='s', label='FORMULA 1')
ax.legend()
```

- A) Four separate figures are produced
- B) The legend lists the four label= values
- C) Each group has a different marker shape
- D) The points of each group are joined by a line
- E) Four groups of points are drawn on one Axes

**102.** top10_channels holds ten channels (channel_title) and their number of unique trending videos (video_id). Which statements about this snippet are correct? Select all that apply.  *(select all that apply)*

```python
top10_channels = top10_channels.sort_values(by='video_id')
fig, ax = plt.subplots()
ax.barh(top10_channels.channel_title, top10_channels.video_id)
ax.set_title('Unique Number of Trending Videos')
```

- A) barh() would have sorted the bars without sort_values()
- B) The bars are in order of value because the data were sorted first
- C) The bars are in alphabetical order of channel name
- D) The channel names are listed along the y-axis
- E) Bar length shows each channel's number of videos
- F) The bars are horizontal

**103.** Which statements about keyword arguments of scatter() and plot() match the Lecture 3 notebook? Select all that apply.  *(select all that apply)*

- A) marker='s' in scatter() sets the size of the points
- B) s='*' in scatter() draws star-shaped points
- C) s=5 in scatter() makes every point small
- D) marker='^' in scatter() draws triangular points
- E) label='NBA' names a group so that ax.legend() can list it


## L4 Data, tidy data

**104.** How does Lecture 4 define data?

- A) Measurements made by instruments
- B) Only numbers stored in a table
- C) Information that has been summarised
- D) Any sort of recorded information

**105.** According to the Lecture 4 'Working with data' slide, which choices are tied to the data you have? Select all that apply.  *(select all that apply)*

- A) The Python version to install
- B) The plot types
- C) The operating system to use
- D) The stylistic details
- E) The perspective of the story to tell
- F) The statistical analyses to use

**106.** Which properties did Lecture 4 attach to raw (underlying) data? Select all that apply.  *(select all that apply)*

- A) It may reduce the scope of analysis
- B) It allows for wider exploration
- C) It may be expensive to store
- D) It is the most detailed, granular form
- E) It can be rebuilt from a summary table

**107.** Which properties did Lecture 4 attach to summarized data? Select all that apply.  *(select all that apply)*

- A) It provides different data characteristics, such as counts and totals
- B) It lets every individual record be recovered
- C) It may reduce the scope of analysis
- D) It is the most granular form of the data
- E) It may provide efficient storage

**108.** A table has one row per film company with the columns Movie Count, Minimum Rating, Maximum Rating and Total Worldwide Gross. A colleague asks for the rating of one specific film. Following Lecture 4, what is the right answer?

- A) It can be found by melting the summary table with pandas
- B) It can be read off directly from the Minimum Rating column
- C) It cannot be recovered: summaries come from raw data, not the reverse
- D) It equals the total gross divided by the movie count

**109.** df is the Lecture 4 movie table: one row per movie with the columns Original Title, Company, Rating and Gross Worldwide. In Lecture 4's terms, what kind of data does this line produce?

```python
df.groupby('Company').count().reset_index()
```

- A) Tidy raw data: the same movie rows, sorted by company name
- B) Summarized data: one row per company holding counts of its movies
- C) Raw data: one row per movie, with Company moved to the index
- D) Melted data: rows of company with variable and value columns

**110.** On the Lecture 4 'Derived Data' slide, raw data passes through a transform to give derived data. Which of these were shown as examples of derived data? Select all that apply.  *(select all that apply)*

- A) Percentage
- B) Time elapsed
- C) Distribution (mean / standard deviation)
- D) The original raw records
- E) Range (min to max)
- F) The file name of the dataset

**111.** Which description of continuous and categorical data matches Lecture 4?

- A) Continuous is qualitative with a finite set of values; categorical is quantitative with an infinite set
- B) Continuous and categorical are both quantitative; they differ in whether zero is a meaningful value
- C) Continuous data is the raw form and categorical data is the summarized form of the same information
- D) Continuous is quantitative with an infinite set of values; categorical is qualitative with a finite set

**112.** The Lecture 4 movie table has the columns Original Title, Company (Marvel or DC), Rating (e.g. 7.6) and Gross Worldwide (e.g. 863756051). Which columns did the lecture mark as categorical? Select all that apply.  *(select all that apply)*

- A) Rating
- B) Gross Worldwide
- C) Company
- D) Original Title

**113.** Lecture 4 shows two charts of movie ratings. One is a horizontal bar plot with one bar per movie. The other puts the movie titles on the y-axis and rating on the x-axis, and joins the movies with a line. Why is the line version marked wrong?

- A) Ratings always have to be drawn on the vertical axis
- B) In-between values on the categorical axis do not make sense
- C) The rating axis of the line plot does not start at zero
- D) A line plot cannot display more than about ten points

**114.** df is the Lecture 4 movie table, sorted by Rating. Lecture 4 marked the chart made by this snippet as wrong. Which replacement for the second line gives the version that was marked right?

```python
fig, ax = plt.subplots()
ax.plot(df['Rating'], df['Original Title'])
```

- A) ax.barh(df['Original Title'], df['Rating'])
- B) ax.plot(df['Original Title'], df['Rating'])
- C) ax.scatter(df['Rating'], df['Rating'])
- D) ax.plot(df['Rating'], df['Original Title'], linestyle='dashed')

**115.** What does the acronym TNOIR stand for in Lecture 4?

- A) Tidy, Nominal, Ordered, Interval, Range
- B) Textual, Numeric, Ordinal, Integer, Real
- C) Textual, Nominal, Ordinal, Interval, Ratio
- D) Tabular, Numeric, Ordered, Indexed, Raw

**116.** According to Lecture 4, who originally developed the NOIR scale, in 1946?

- A) John Tukey
- B) Hadley Wickham
- C) Edward Tufte
- D) Stanley Stevens

**117.** Which of these definitions match Lecture 4's TNOIR scale? Select all that apply.  *(select all that apply)*

- A) Ordinal: categorical data with order
- B) Nominal: categorical data without order
- C) Ratio: continuous data with a true zero
- D) Interval: continuous data with a true zero
- E) Textual: human language, unstructured

**118.** Which TNOIR types did Lecture 4 label as quantitative? Select all that apply.  *(select all that apply)*

- A) Interval
- B) Textual
- C) Ordinal
- D) Ratio
- E) Nominal

**119.** Lecture 4 describes textual data such as newspaper articles, product descriptions and speech transcripts as unstructured. What did it say is needed before such data can be worked with?

- A) The removal of all numbers so that only words remain
- B) A transform, e.g. to keyword frequencies or to tokens and embeddings
- C) Nothing: the text can be placed directly on a plot axis
- D) A conversion of every word into an ordinal rank value

**120.** Which of these did Lecture 4 give as examples of nominal data? Select all that apply.  *(select all that apply)*

- A) Meals available on a restaurant menu
- B) Gender of a survey participant
- C) Olympic medal type (gold, silver, bronze)
- D) Sport events in the Olympics
- E) Satisfaction rating from 1 to 5 stars
- F) T-shirt colours

**121.** A dataset codes a game move as 1 = Rock, 2 = Paper, 3 = Scissors. Following Lecture 4, how should this column be treated?

- A) As ratio: the codes are numbers that start close to zero
- B) As nominal: the numbers are only labels and carry no order
- C) As ordinal: the codes can be ranked because 1 < 2 < 3
- D) As interval: the codes are spaced one unit apart

**122.** T-shirt sizes XS, S, M, L, XL and XXL are which type of data on Lecture 4's TNOIR scale?

- A) Ordinal
- B) Nominal
- C) Interval
- D) Ratio

**123.** Forecast temperature in degrees Celsius is which TNOIR type, and why?

- A) Interval, because differences are meaningful but 0°C is not a true zero
- B) Nominal, because the values are labels on a thermometer scale
- C) Ordinal, because temperatures can be ranked but not subtracted
- D) Ratio, because a forecast of 20°C is twice as hot as one of 10°C

**124.** Which statements about interval data match Lecture 4? Select all that apply.  *(select all that apply)*

- A) It can have negative values
- B) Consecutive values are separated by equal, consistent amounts
- C) Its zero is not a true zero
- D) Ratios between values are meaningful
- E) It is a qualitative type of data

**125.** Which of these did Lecture 4 classify as ratio data? Select all that apply.  *(select all that apply)*

- A) Forecast amount of rainfall (mm)
- B) Age in years
- C) Satisfaction rating (1 to 5 stars)
- D) Number of sales of a book
- E) Latitude and longitude
- F) Distance of a winning long jump (m)

**126.** Which of these are part of the definition of tidy data used in Lecture 4? Select all that apply.  *(select all that apply)*

- A) Every row is an observation
- B) Every column is numeric
- C) Every cell is a single value
- D) Every table is sorted by its index
- E) Every column is a variable

**127.** A movie table has the columns Original Title, Marvel Rating, Marvel Gross Worldwide, DC Rating and DC Gross Worldwide. Marvel films have blanks in the DC columns and DC films have blanks in the Marvel columns. Which tidy-data problem did Lecture 4 identify here?

- A) A cell contains more than one value
- B) Multiple variables are stored in a single column
- C) An observation is split across multiple rows
- D) A variable is split across multiple columns

**128.** A movie table has the columns Original Title, Company, variable and value. Each film has one row where variable is 'Rating' and another where variable is 'Gross Worldwide', with the number in value. Why did Lecture 4 mark this layout as not tidy?

- A) A variable is split across multiple columns
- B) The table has no column that identifies a movie
- C) A cell contains more than one value
- D) Multiple variables are stored in a single column

**129.** In a movie table, every film appears on two rows: one row has its Rating filled in and Gross Worldwide blank, and the next has Gross Worldwide filled in and Rating blank. Which tidy-data problem did Lecture 4 identify here?

- A) A variable is split across multiple columns
- B) Multiple variables share a single column
- C) Cells contain more than one value
- D) Observations are split across multiple rows

**130.** A movie table has a column headed 'Rating / Gross Worldwide' whose entries look like '7.6 / 863756051'. Which tidy-data rule does this break?

- A) Every table has an index
- B) Every column has a header
- C) Every cell is a single value
- D) Every row is an observation

**131.** According to Lecture 4, tidy data was originally popularized by which community?

- A) The R programming language
- B) The MATLAB plotting toolbox
- C) The Excel pivot-table feature
- D) The SQL database standard

**132.** What does pandas .melt() do, as described in Lecture 4?

- A) Converts column data into key-value pairs, taking a table from wide to long
- B) Removes the rows of a table that contain missing or duplicated values
- C) Spreads key-value pairs back out so that each key gets its own column
- D) Aggregates the rows that share a key by taking the mean of their values

**133.** In df.melt(id_vars=[...], value_vars=[...]), what do the two arguments list?

- A) id_vars: the new names for the columns; value_vars: the old names of the same columns
- B) id_vars: the identifier columns kept as they are; value_vars: the columns turned into key-value pairs
- C) id_vars: the rows of the table that are kept; value_vars: the rows of the table that are dropped
- D) id_vars: the columns turned into key-value pairs; value_vars: the identifier columns kept as they are

**134.** df is the tidy movie table with 14 rows and the columns Original Title, Company, Rating and Gross Worldwide. Which statements about df_melt are correct? Select all that apply.  *(select all that apply)*

```python
df_melt = df.melt(id_vars=['Original Title'],
                  value_vars=['Company', 'Rating', 'Gross Worldwide'])
```

- A) It holds the same data as df, arranged differently
- B) Its Rating numbers are averaged per company
- C) It has 14 rows and 5 columns
- D) It has the columns Original Title, variable and value
- E) It has 42 rows, three for each movie

**135.** df is the tidy movie table with 14 rows and the columns Original Title, Company, Rating and Gross Worldwide. What does the result of this call look like?

```python
df.melt(id_vars=['Original Title', 'Company'],
        value_vars=['Rating', 'Gross Worldwide'])
```

- A) 14 rows with the columns Original Title, Company, Rating and Gross Worldwide
- B) 28 rows with the columns Original Title, Rating and Gross Worldwide
- C) 2 rows with the columns variable and value, one row for each melted column
- D) 28 rows with the columns Original Title, Company, variable and value

**136.** This is the first melt in the Lecture 4 notebook. Which column is kept as the identifier, and what happens to the others?

```python
df.melt(id_vars=['Gross Worldwide'],
        value_vars=['Original Title', 'Company', 'Rating'])
```

- A) Gross Worldwide is dropped; the other three columns are kept as they are
- B) Original Title is kept; the other three are replaced by 'key' and 'data' columns
- C) Gross Worldwide is kept; the other three are replaced by 'variable' and 'value' columns
- D) All four columns are kept, and 'variable' and 'value' columns are added to them

**137.** What does the sort_values() call add to the melted table df2?

```python
df2 = df.melt(id_vars=['Original Title'],
              value_vars=['Company', 'Rating', 'Gross Worldwide']
             ).sort_values(by='Original Title')
```

- A) The Original Title column becomes the index of the melted table
- B) Rows with a repeated title are removed, leaving one row per movie
- C) Rows are ordered by title, so each movie's three rows sit together
- D) The value column is sorted from its smallest to its largest entry

**138.** What does the last line return?

```python
df2 = df.melt(id_vars=['Original Title'],
              value_vars=['Company', 'Rating', 'Gross Worldwide'])
df2[df2.variable == 'Gross Worldwide'].value
```

- A) The three variable names in df2
- B) The title of each movie in df
- C) The worldwide gross of each movie
- D) The mean worldwide gross

**139.** df2 is the melted movie table with the columns Original Title, variable and value, where variable is one of 'Company', 'Rating' or 'Gross Worldwide'. What does this line return?

```python
df2[df2['Original Title'] == 'Joker']
```

- A) Three rows: Joker's Company, Rating and Gross Worldwide as variable/value pairs
- B) Fourteen rows: all movies, with the rows that belong to Joker listed first
- C) One row: Joker's Company, Rating and Gross Worldwide in three separate columns
- D) Three rows: the movies whose Company, Rating or Gross Worldwide equals 'Joker'

**140.** df is the tidy movie table (Original Title, Company, Rating, Gross Worldwide). One line of this snippet fails. Which one, and why?

```python
df2 = df.melt(id_vars=['Original Title'],
              value_vars=['Company', 'Rating', 'Gross Worldwide'])
fig, ax = plt.subplots()
ax.scatter(df2['Rating'], df2['Gross Worldwide'])
```

- A) The scatter() line: df2 has no Rating or Gross Worldwide column
- B) The melt() line: id_vars has to list at least two columns
- C) No line fails: scatter() un-melts the data on its own first
- D) The subplots() line: it has to be given the DataFrame df2

**141.** df is the tidy movie table. What does this snippet draw, and why is it this simple?

```python
fig, ax = plt.subplots()
ax.scatter(df['Rating'], df['Gross Worldwide'])
```

- A) One point per movie, rating on x and gross on y; each variable is its own column
- B) A line joining the movies in order of rating; scatter() sorts the rows by x
- C) Two points per movie; rating and gross are plotted as two separate series
- D) One point per company; scatter() groups the rows of df by the Company column

**142.** df_melt has the columns Original Title, variable and value. Which call un-melts it, as in the Lecture 4 notebook?

- A) df_melt.pivot(index=['Original Title'], columns='variable', values='value')
- B) df_melt.melt(id_vars=['Original Title'], value_vars=['variable', 'value'])
- C) df_melt.pivot(index=['value'], columns='Original Title', values='variable')
- D) df_melt.pivot(index=['variable'], columns='value', values='Original Title')

**143.** df_melt was made by melting Company, Rating and Gross Worldwide with Original Title as the identifier. Which columns does out have?

```python
out = df_melt.pivot(index=['Original Title'], columns='variable',
                    values='value').reset_index()
```

- A) variable and value only, with one row for each of the three keys
- B) Original Title, plus one column each for Company, Gross Worldwide and Rating
- C) Original Title, variable and value, exactly as in the melted table
- D) Original Title only, with everything else moved into the index

**144.** Why does the Lecture 4 notebook chain .reset_index() after .pivot() in this line?

```python
df_melt.pivot(index=['Original Title'], columns='variable', values='value').reset_index()
```

- A) pivot() shuffles the order of the rows; reset_index() puts them back into their original order
- B) pivot() makes the identifier variables the index; reset_index() turns them back into regular columns
- C) pivot() drops the identifier variables; reset_index() reads them again from the original CSV
- D) pivot() returns a Series object; reset_index() is what converts it into a DataFrame

**145.** df is the tidy movie table, in which every Original Title is unique. What is the result of this chain?

```python
(df.melt(id_vars=['Original Title'],
         value_vars=['Company', 'Rating', 'Gross Worldwide'])
   .pivot(index=['Original Title'], columns='variable', values='value')
   .reset_index())
```

- A) A table with three rows per movie, because pivot() cannot undo a melt on three columns
- B) A table with one row per movie again, with Company, Rating and Gross Worldwide as columns
- C) A table with one row per company, because pivot() groups the movies by their company
- D) A table with a single row, because pivot() aggregates all of the values into totals

**146.** In the movie table every Original Title is unique, but Company is either Marvel or DC. Which statements about this 'dangerous melt' match Lecture 4? Select all that apply.  *(select all that apply)*

```python
df_melt = df.melt(id_vars=['Company'],
                  value_vars=['Original Title', 'Rating', 'Gross Worldwide'])
```

- A) The Rating values are deleted from the melted table
- B) pivot() cannot be used to un-melt the result back into the original table
- C) Company is not a unique identifier, since many movies share one company
- D) melt() refuses to run when id_vars is a text column
- E) All the values are still present, but they can no longer be tied to a specific movie

**147.** df_melt was made by melting the movie table with Company as the only identifier, so it has the columns Company, variable and value. Why can this call not rebuild the original one-row-per-movie table?

```python
df_melt.pivot(index='Company', columns='variable', values='value')
```

- A) Company takes only the values Marvel and DC, so it cannot identify individual movies
- B) The columns= argument has to name Company, and index= has to name the variable column
- C) pivot() only works on numbers, and the value column also contains the movie titles
- D) reset_index() is missing, and without it pivot() always returns an empty table

**148.** According to the Lecture 4 summary and slides, which statements about melt() and pivot() are correct? Select all that apply.  *(select all that apply)*

- A) They may help rearrange data to match the API of another library
- B) pivot() is the tool for aggregating duplicate entries
- C) They may help rearrange untidy data into a tidy format
- D) melt() is used to delete columns that are not needed
- E) They are useful for managing the shape of your data

**149.** Which statements about the three arguments in this call match the Lecture 4 notebook? Select all that apply.  *(select all that apply)*

```python
df_melt.pivot(index=['Original Title'], columns='variable', values='value')
```

- A) columns= lists the columns to remove from the result
- B) index= names the identifier variable(s)
- C) values= names the column that contains the values
- D) values= names a function for combining duplicate rows
- E) columns= names the column that contains the key names

**150.** df is the tidy movie table with 14 movies. Which statements about the last line are correct? Select all that apply.  *(select all that apply)*

```python
df2 = df.melt(id_vars=['Original Title'],
              value_vars=['Company', 'Rating', 'Gross Worldwide'])
df2[df2.variable == 'Rating']
```

- A) It returns one number, the mean rating
- B) Every returned row has 'Rating' in the variable column
- C) The ratings themselves are in the value column
- D) The result has a column named Rating
- E) It returns 14 rows, one for each movie

**151.** Which of these did Lecture 4 give as examples of ordinal data? Select all that apply.  *(select all that apply)*

- A) T-shirt colours
- B) Satisfaction rating (1 to 5 stars)
- C) Olympic medals (gold, silver, bronze)
- D) T-shirt sizes (XS to XXL)
- E) Latitude and longitude
- F) Age in years

**152.** Following Lecture 4's distinction between interval and ratio data, which of these statements are valid? Select all that apply.  *(select all that apply)*

- A) The step from 10°C to 20°C is the same size as the step from 20°C to 30°C
- B) A rainfall of 0 mm means there was no rain at all
- C) A 40-year-old is twice as old as a 20-year-old
- D) A temperature of 0°C means there is no temperature at all
- E) A day at 20°C is twice as hot as a day at 10°C


## L5 Matplotlib customizations

**153.** The lecture states that in Matplotlib "everything is customizable". Which points, including the handwritten caveats, appear on that slide? Select all that apply.  *(select all that apply)*

- A) You have complete control over the visualization
- B) Really creative designs are possible, but they require trial and error
- C) Sensible statistical summaries are computed for you by default
- D) Only axes-level elements can be changed, not the figure itself
- E) All elements can be modified, but the customization is manual

**154.** The lecture re-creates a Reuters chart of recommended hours of sleep by age and calls it a Marimekko (or mosaic) chart. Which description does the lecture give for this chart type?

- A) A stacked area plot over time
- B) A variable-width stacked bar plot
- C) A mirrored, smoothed density plot
- D) A histogram with equal-width bins

**155.** In the lecture's sleep chart, each age bracket becomes a bar group. Select all that apply to how those bars are built in the notebook.  *(select all that apply)*

- A) All bars have equal width and the x tick spacing is varied instead
- B) The bar width is the span of the age bracket (max age minus min age)
- C) The bar height encodes the number of people in each age bracket
- D) The bar x-position is the midpoint of the age bracket
- E) Two bars are drawn per bracket: a solid lower bar and a hatched upper bar

**156.** For an age bracket with Min age 6 and Max age 12, what values do these two lines produce for that row?

```python
df['x_pos'] = (df['Max age'] + df['Min age']) / 2
df['x_width'] = df['Max age'] - df['Min age']
```

- A) x_pos = 6 and x_width = 6
- B) x_pos = 9 and x_width = 6
- C) x_pos = 9 and x_width = 12
- D) x_pos = 6 and x_width = 12

**157.** In this call from the sleep chart, where does the bar sit along the y-axis?

```python
ax.bar(row['x_pos'], width=row['x_width'],
       bottom=row['lower'], height=row['upper'] - row['lower'],
       hatch="///////", color="#4789be")
```

- A) From lower up to lower plus upper
- B) From upper minus lower up to upper
- C) From 0 up to upper minus lower
- D) From lower up to upper

**158.** Select all statements that correctly describe the ax.bar arguments used to build the sleep chart.  *(select all that apply)*

- A) width= sets the individual width of each bar
- B) hatch= fills the bar with a line pattern such as diagonal stripes
- C) bottom= sets the colour drawn underneath the bar
- D) height= gives the y-coordinate of the top of the bar
- E) edgecolor= creates the separating line between neighbouring bars

**159.** How does the lecture obtain the exact colours used in the original Reuters sleep graphic?

- A) By reading them from a colour column in sleep.csv
- B) By generating them from a colormap over the age values
- C) By taking the first six colours of a Seaborn palette
- D) By sampling them from the original image in an image editor

**160.** fig and ax come from fig, ax = plt.subplots(). Select all correct statements about these two lines.  *(select all that apply)*

```python
fig.patch.set_facecolor("#0c3759")
ax.set_facecolor("#4789be")
```

- A) The first line recolours the bars already drawn on the axes
- B) The second line overrides the first, so one colour is used everywhere
- C) The second line colours the background inside the axes
- D) The first line colours the region outside the axes, around the plot

**161.** What is the visible effect of this line on the sleep chart?

```python
ax.tick_params('x', length=0, labelcolor='#f3e2c0')
```

- A) The x tick labels are moved so they touch the axis line
- B) x tick marks disappear, but their labels stay and are recoloured
- C) Both the x tick marks and their labels are removed from the axis
- D) x tick labels disappear, but the tick marks stay and are recoloured

**162.** What do these two lines produce on the y-axis?

```python
ax.set_yticks(range(0, 25))
ax.set_yticklabels([0] + ['']*5 + [6] + [''] + [8] + [''] + [10] + ['']
                   + [12] + ['']*5 + [18] + ['']*5 + [24])
```

- A) An error, because labels must all be the same data type
- B) Twenty-five numbered ticks, since empty strings are replaced by defaults
- C) Tick marks only at 0, 6, 8, 10, 12, 18 and 24, each with a number
- D) A tick mark at every hour from 0 to 24, with numbers shown only at chosen hours

**163.** Consider how the x-axis labels of the sleep chart are built. Select all that apply.  *(select all that apply)*

```python
ax.set_xticks([1, 6, 12, 18, 65])
ax.set_xticklabels(['1', '6', '12', '18', ''])
ax.text(65, -0.85, '65 and older', color='#f3e2c0')
```

- A) ax.text cannot draw below the x-axis, so that label gets clipped
- B) set_xticklabels deletes the tick at x = 65 from the axis entirely
- C) A tick exists at x = 65, but its tick label is an empty string
- D) The '65 and older' text is placed by hand in data coordinates
- E) A default tick label, centred on its tick, would be aligned wrongly here

**164.** What do these two lines do to the y-axis label?

```python
ax.set_ylabel('Hours\nof sleep', rotation='horizontal',
              color='#f3e2c0', fontweight='bold')
ax.yaxis.set_label_coords(-0.07, 0.58)
```

- A) Make it a bold two-line label that reads horizontally and sits off-centre beside the axis
- B) Make it a bold vertical label centred on the axis and shifted 0.58 inches
- C) Move it inside the plotting area at the data point (-0.07, 0.58)
- D) Create two separate labels, one at the top and one at the bottom of the axis

**165.** Select all that apply to the effect of these two lines on the sleep chart.  *(select all that apply)*

```python
ax.spines['left'].set_position(('outward', 8))
ax.spines['left'].set_visible(False)
```

- A) The y tick marks end up offset from the plot's frame
- B) The y-axis tick labels are removed from the chart
- C) The line of the left spine itself is hidden
- D) The left spine is moved outward from the plotting area
- E) The x-axis limits are widened by 8 units on the left

**166.** What does this call add to the sleep chart?

```python
ax.plot([18, 18], [0, 24], color='white', linestyle='--', linewidth=1)
```

- A) Two white point markers at (18, 0) and (18, 24)
- B) A diagonal dashed white line from (18, 18) to (0, 24)
- C) A vertical dashed white line at x = 18, from y = 0 to y = 24
- D) A horizontal dashed white line at y = 18, from x = 0 to x = 24

**167.** The axes has ax.set_ylim((0, 24)). Where does the text from this call appear?

```python
ax.text(-1.5, -1.6, 'year old', color='#f3e2c0')
```

- A) Inside the frame, since the y-limits expand to include it
- B) Just below the x-axis, outside the plotting frame
- C) Nowhere, since text outside the axis limits is clipped
- D) At the top of the frame, since negative values wrap around

**168.** How does the lecture create the crescent moon icon in the sleep chart?

- A) Two overlapping scatter circles, one matching the background
- B) A pie wedge with part of its angular range left out
- C) A text call using a moon character in a large font
- D) One scatter point drawn with a built-in crescent marker style

**169.** What does the for loop in this snippet add around the scatter point?

```python
ax.scatter(42.5, 18.5, marker='o', s=150, color='#95cef2')
r1, r2 = 1.1, 1.6
for i in range(24):
    a = i / 24 * 2 * np.pi
    x = [r1 * np.cos(a) + 42.5, r2 * np.cos(a) + 42.5]
    y = [r1 * np.sin(a) * 9/16 + 18.5, r2 * np.sin(a) * 9/16 + 18.5]
    ax.plot(x, y, color='#95cef2', linewidth=1)
```

- A) 24 short line segments radiating outward, forming the sun's rays
- B) 24 concentric circles of increasing radius around the point
- C) One closed polygon with 24 corners outlining the sun
- D) 24 extra scatter markers arranged in a ring around the point

**170.** The original chart has an 'Age' label with arrows below the x-axis. Why does the lecture add a new axes to the figure to draw those arrows?

- A) The arrows need their own y-scale measured in years of age
- B) Matplotlib does not draw line plots outside the frame of an axes
- C) Scatter markers cannot be placed on an axes with hidden spines
- D) Bold text cannot be drawn on an axes that has a custom facecolor

**171.** The figure background is #0c3759. Select all that apply to this snippet.  *(select all that apply)*

```python
ax_age = fig.add_axes((0.4, 0, 0.32, 0.1))
ax_age.set_facecolor("#0c3759")
for side in ['left', 'bottom', 'right', 'top']:
    ax_age.spines[side].set_visible(False)
ax_age.set_xticks([])
ax_age.set_yticks([])
```

- A) The original axes is deleted and replaced by ax_age
- B) The tuple gives x and y limits in the data units of the original axes
- C) The new axes blends in because its facecolor matches the figure background
- D) A second axes is added to the same figure at a stated position and size
- E) All four border lines of the new axes are hidden
- F) Passing empty lists removes the new axes' tick marks and tick labels

**172.** On the extra 'Age' axes, a thin horizontal line is drawn with ax_age.plot. What does this additional call contribute?

```python
ax_age.scatter(0.2, 0.45, color='#f3e2c0', linewidth=0.5, marker='<', s=8)
```

- A) A left-aligned text label that reads 'less than'
- B) A tick mark on the left spine of the extra axes
- C) A small left-pointing triangle that acts as the arrowhead
- D) A second line segment that extends the first one leftward

**173.** Which elements of the re-created sleep chart were built in the way stated, according to the lecture's notebook? Select all that apply.  *(select all that apply)*

- A) Range labels such as '9-12': individual ax.text calls
- B) The hatched band: an area fill between two curves
- C) The recommended-hours bars: one histogram call
- D) The centre of the sun: a scatter plot of a single point
- E) The sun's rays: a series of line plots

**174.** According to the summary of the Matplotlib customization lecture, which statements hold? Select all that apply.  *(select all that apply)*

- A) Most of the code was calls to text(), plot() and scatter()
- B) The re-creation matched the original in every minor detail
- C) A specialised icon library was needed for the sun and moon
- D) The final visual look matters more than how clean the code is
- E) Most problems were solved by using simple Matplotlib creatively

**175.** The lecture argues it is acceptable that the code for the sleep chart is long and hand-tuned rather than clean and reusable. What reason does it give?

- A) Clean code makes figures render noticeably slower
- B) Seaborn can tidy the code automatically afterwards
- C) Most visualizations are unique and rarely repeated
- D) Matplotlib does not allow plot calls inside functions


## L6 Seaborn

**176.** A slide shows two stacked boxes joined by a downward arrow. The top box reads "High-level interface for statistical plots" and the bottom box reads "Core plotting library". Which libraries do the top and bottom boxes stand for?

- A) Seaborn on top, built on pandas below
- B) Matplotlib on top, built on Seaborn below
- C) Seaborn on top, built on Matplotlib below
- D) pandas on top, built on Matplotlib below

**177.** According to the lecture, what weakness of Matplotlib does Seaborn aim to remove while keeping Matplotlib's main strength?

- A) The fine-grain control over elements, while keeping its quick defaults
- B) The need to use pandas for data, while keeping its statistical functions
- C) The manual effort needed for decent plots, while keeping fine-grain control
- D) The dependence on Axes objects, while keeping its colour palettes

**178.** Which of the following are listed in the lecture as advantages of Seaborn? Select all that apply.  *(select all that apply)*

- A) Independence from Matplotlib's Axes objects
- B) Opinionated default parameters
- C) Automatic application of statistical transformations
- D) Interactive zooming in the browser by default
- E) Close integration with pandas
- F) Easy setting and swapping of colour palettes

**179.** The lecture says Seaborn's "default parameters are opinionated". What does the slide's annotation say this means?

- A) Defaults are copied from the user's previous Matplotlib plot
- B) Recommended values based on the data are chosen by default
- C) Every style argument must be given explicitly in each call
- D) Default values are fixed and cannot be changed by the user

**180.** The slide of Seaborn's advantages has a handwritten note beside each item. Which pairings of advantage and note are correct? Select all that apply.  *(select all that apply)*

- A) Close integration with pandas: column names can be passed directly
- B) Built on Matplotlib: creates modifiable Matplotlib objects
- C) Automatically apply statistical transformations: computes the mean, error bars and so on
- D) Easy to set and swap colour palettes: a palette must be defined before any plot is drawn
- E) High-level interface for aesthetic elements: styling is only possible through raw Matplotlib calls

**181.** Seaborn is conventionally imported as sns. According to the lecture, where does this alias come from?

- A) The initials of the fictional character Samuel Norman Seaborn
- B) A Python packaging rule that shortens names to three letters
- C) An abbreviation of the phrase 'statistical numerical suite'
- D) The initials of the three original authors of the library

**182.** In the YouTube trending data, this line extracts the month of each trending date. What earlier step makes the .dt accessor available on trending_date?

```python
df['trending_month'] = df.trending_date.dt.month
```

- A) The column was passed through groupby and mean beforehand
- B) The column was converted to strings with astype(str) after loading
- C) The column was parsed as datetime with parse_dates in pd.read_csv
- D) The column was set as the DataFrame index before the line ran

**183.** What does top4_channels contain after this chain runs?

```python
top4_channels = (df[['video_id', 'channel_title']]
                 .groupby('channel_title').nunique().reset_index()
                 .sort_values(by='video_id', ascending=False)
                 .head(4).channel_title)
```

- A) The names of the 4 channels with the most distinct trending videos
- B) The first 4 channel names when sorted in alphabetical order
- C) The names of the 4 channels with the highest average views
- D) The IDs of the 4 videos that have the highest number of views

**184.** The plot must answer: "What are the average number of views per month for our top channels?" For the Matplotlib version this DataFrame is computed first. According to the lecture, what do the phrases 'per month' and 'per channel' tell you?

```python
df_m = (df[['channel_title', 'trending_month', 'views']]
        .groupby(['channel_title', 'trending_month']).mean().reset_index())
```

- A) Which columns to average with mean()
- B) Which columns to sort the result by
- C) Which columns to drop before plotting
- D) Which columns to use in the groupby

**185.** This Matplotlib code is meant to draw one line per channel with a legend naming each channel. The lines appear but the legend has no entries. Which fix addresses the cause?

```python
fig, ax = plt.subplots()
for channel in top4_channels:
    df_tmp = df_m[df_m.channel_title == channel]
    ax.plot(df_tmp.trending_month, df_tmp.views)
ax.legend()
```

- A) Replace ax.plot with ax.scatter in the loop
- B) Add hue=channel to the ax.plot call
- C) Move ax.legend() to before the for loop
- D) Add label=channel to the ax.plot call

**186.** df has one row per trending video with columns trending_month, views and channel_title. The Matplotlib code below draws average views per month, one line per channel. Which single Seaborn call draws the same lines from the unaggregated df?

```python
df_m = (df[['channel_title', 'trending_month', 'views']]
        .groupby(['channel_title', 'trending_month']).mean().reset_index())
fig, ax = plt.subplots()
for channel in top4_channels:
    df_tmp = df_m[df_m.channel_title == channel]
    ax.plot(df_tmp.trending_month, df_tmp.views, label=channel)
ax.legend()
```

- A) sns.scatterplot(x='trending_month', y='views', hue='channel_title', data=df)
- B) sns.lineplot(x='channel_title', y='views', hue='trending_month', data=df)
- C) sns.lineplot(x='trending_month', y='views', hue='channel_title', data=df)
- D) sns.lineplot(x='trending_month', y='views', data=df)

**187.** df has many rows (videos) for each combination of trending_month and channel_title. What does Seaborn do with the many y values at each x position in this call?

```python
sns.lineplot(x='trending_month', y='views', hue='channel_title', data=df)
```

- A) Draws their mean as the line and shades a 95% confidence interval
- B) Draws every value and joins the points in the order of the rows
- C) Raises an error asking for the data to be aggregated first
- D) Draws their sum as the line and shades the minimum to maximum range

**188.** The lecture draws the same 'average views per month' line plot first with Matplotlib and then with Seaborn. In which ways did the Seaborn version differ, according to the notebook? Select all that apply.  *(select all that apply)*

- A) Seaborn calculated the monthly averages itself
- B) It added shading for the 95% confidence interval of the average
- C) It took one line of code instead of a groupby plus a loop
- D) It plotted the median of the views instead of the mean
- E) It required the data to be averaged per month beforehand

**189.** Select all correct statements about the parameters of sns.lineplot as described in the lecture.  *(select all that apply)*

- A) x= and y= can be column names of the DataFrame passed to data=
- B) data= accepts only NumPy arrays, so DataFrames must be converted
- C) hue= is a grouping variable that produces lines of different colours
- D) hue= takes a single colour name that is applied to every line
- E) x= and y= can also be given arrays of data such as pandas Series

**190.** The lecture highlights two important features of how Seaborn integrates with Matplotlib. Select both.  *(select all that apply)*

- A) Matplotlib methods stop working on an Axes once Seaborn has drawn on it
- B) Seaborn figures must be saved with a Seaborn function, not Matplotlib
- C) Seaborn plotting functions return a Matplotlib Axes object
- D) Seaborn can draw onto an existing Axes passed with ax=

**191.** Select all that apply to the plot produced by this code.  *(select all that apply)*

```python
ax = sns.lineplot(x='trending_month', y='views', data=df,
                  hue='channel_title', legend=False)
ax.set_title('Top 4 Trending YouTube Channels')
ax.set_yscale('log')
```

- A) The call fails as lineplot returns None
- B) One coloured line per channel is drawn
- C) The y-axis uses a logarithmic scale
- D) The title is set by a Seaborn-only method
- E) No legend is shown on the plot

**192.** A figure has two side-by-side panels. Which replacement for the blank makes Seaborn draw the line plot in the right-hand panel?

```python
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 5))
sns.lineplot(x='trending_month', y='views', data=df,
             hue='channel_title', ____)
```

- A) ax=ax2
- B) data=ax2
- C) subplot=2
- D) fig=fig

**193.** Select all that apply to this call.  *(select all that apply)*

```python
sns.lineplot(x=df.trending_month, y='views', data=df,
             hue=df.channel_title, ax=ax)
```

- A) Mixing arrays and column-name keys in one call is allowed
- B) x and hue are given as pandas Series, i.e. arrays of data
- C) y refers by name to a column of the DataFrame given in data=
- D) The call fails because x and y must be the same kind of argument
- E) A hue given as a Series is ignored, so only one line is drawn

**194.** You want to use sns.lineplot(x=..., y=..., hue=..., data=df) to compare monthly views of several channels. The lecture says Seaborn works well with tidy data. Which table layout fits that interface?

- A) One row per video, with columns trending_month, views and channel_title
- B) One row in total, with a column for every month and channel pair
- C) One row per channel, with a separate views column for each month
- D) One row per month, with a separate views column for each channel

**195.** df has one row per video with columns views, likes and channel_title, and ax is an existing Axes. Select all that apply to this scatter plot.  *(select all that apply)*

```python
sns.scatterplot(x='views', y='likes', data=df,
                hue='channel_title', style='channel_title', ax=ax)
```

- A) The points are drawn on the existing Axes ax
- B) Each channel is drawn in a separate subplot
- C) Each channel's points get their own colour
- D) Each channel's points get their own marker shape
- E) Each point's size is scaled by its number of views

**196.** A Seaborn scatter plot of likes against views is drawn onto ax. A few videos have huge counts, so most points are squeezed into one corner. Which follow-up, used in the lecture's notebook, spreads the points out?

- A) Group the DataFrame by channel and plot only the mean values
- B) Pass style='log' to sns.scatterplot along with the hue column
- C) Call sns.set_palette('log') before drawing the scatter plot
- D) Call ax.set_xscale('log') and ax.set_yscale('log') on the Axes

**197.** Which statements match the lecture's summary of Seaborn? Select all that apply.  *(select all that apply)*

- A) It lets you skip many common, tedious tasks
- B) It should be used instead of pandas for loading and cleaning data
- C) It creates plots with a nice aesthetic and can do many transformations for you
- D) It still allows the fine-grain Matplotlib tuning learned earlier
- E) It removes the need to ever touch a Matplotlib Axes object


## L7 Histograms, box and violin plots

**198.** The lecture finds a percentile with the rank i = (P/100)(n - 1) + 1 and interpolates linearly when i is not an integer. For the sorted data 12, 15, 18, 22, 25, 30, 34, 40 (n = 8), what is the 25th percentile (first quartile)?

- A) 17.25
- B) 18
- C) 16.5
- D) 15

**199.** With the lecture's percentile method, a rank of i = 6.25 is obtained for sorted values x1, x2, ..., x8. How is the percentile value determined?

- A) x7, by rounding the rank up
- B) x6 + 0.75 (x7 - x6)
- C) x6 + 0.25 (x7 - x6)
- D) (x6 + x7) / 2

**200.** On the lecture's distributions slide, which statistic is introduced as measuring the "spread" of values, and how is it computed?

- A) Mean: the sum of all of the values in the data divided by n - 1
- B) Median: the largest value minus the smallest value, divided by 2
- C) Standard deviation: square root of the sum of squared deviations over n - 1
- D) Standard deviation: the sum of absolute deviations from the mean over n

**201.** A summary table of used-car prices shows count 99187, mean 16805, std 9866, min 450, 25% 9999, 50% 14495, 75% 20870, max 159999. Which readings match the lecture's annotations? Select all that apply.  *(select all that apply)*

- A) The std row is the number of cars in the data set
- B) The 25% to 75% rows give the "typical" price range
- C) The table gives a sense of the data but not its shape
- D) The mean is read as the "average" price
- E) The 50% row is the mean of all the car prices

**202.** According to the lecture, how does a histogram relate to a bar plot?

- A) It is similar, but its x-axis is also quantitative, cut into discrete bins
- B) It is unrelated, since a histogram needs two quantitative variables
- C) It is similar, but its y-axis is categorical instead of quantitative
- D) It is identical, except that its bars are drawn touching each other

**203.** Three histograms show the same Hyundai used-car prices with 20 bins, 100 bins and 1000 bins. Which statements match the lecture's discussion? Select all that apply.  *(select all that apply)*

- A) The number of bins changes only the y-axis labels, not the apparent shape
- B) More bins are always better because no information is lost
- C) The 100-bin version reveals two distinct peaks in the prices
- D) The 20-bin version is too coarse and does not show enough detail
- E) The 1000-bin version shows too much detail and looks noisy

**204.** A cumulative histogram of Hyundai used-car prices rises steeply and then stays flat from roughly $38K to the right-hand end at $160K. What does the flat part tell you?

- A) Almost all cars cost less than about $38K, so hardly any are added beyond it
- B) Most cars cost more than about $38K, so the bars stay at their highest level
- C) Prices above about $38K are equally common in every bin up to $160K
- D) The bins above about $38K were merged into a single wide bin by default

**205.** A graphic shows four small histograms of foundation make-up lightness (0 = dark, 100 = light) for US bestsellers, Nigeria, Japan and India. The US bars span from about 10 to 100; Nigeria's bars sit mostly between 30 and 70; Japan's and India's bars sit mostly above 60. What does the lecture conclude?

- A) The US range has the least variety, while Nigeria, Japan and India each cover the full lightness scale
- B) The US range has the most variety, Nigeria focuses on darker shades, Japan and India mainly have lighter shades
- C) Nigeria focuses on lighter shades, while Japan and India mainly have darker shades than the US
- D) All four markets have the same distribution and differ only in how many products are on sale

**206.** x holds used-car prices. Compared with ax.hist(x, bins=100), what does adding density=True change, according to the lecture?

```python
ax.hist(x, bins=100, density=True)
```

- A) The histogram is normalized so that its total area equals 1
- B) The bar heights are rescaled so that they add up to 100
- C) The bars are replaced by a smooth mirrored density shape
- D) Each bar shows the running total of all bars to its left

**207.** Select all correct statements about Matplotlib's .hist(x, bins=n) as summarised on the lecture slide.  *(select all that apply)*

- A) hue= splits x into one histogram per category
- B) cumulative=True plots the cumulative distribution
- C) bins must be the name of a DataFrame column
- D) bins can be the number of bins
- E) bins can be a list of bin edges, which allows variable widths

**208.** Besides bins, the lecture slide lists several useful options of sns.histplot(). Which of these are on that list? Select all that apply.  *(select all that apply)*

- A) binwidth
- B) multiple
- C) element
- D) density_norm
- E) stat
- F) inner

**209.** Select all statements that are true of the standard box plot as annotated in the lecture.  *(select all that apply)*

- A) The whiskers are based on 1.5 times the inter-quartile range
- B) The line inside the box marks the mean
- C) Points beyond the whiskers are drawn individually as outliers
- D) The box extends from the 25th percentile (Q1) to the 75th percentile (Q3)
- E) The line inside the box marks the median
- F) The thickness of the box encodes the number of observations

**210.** A box plot of prices has Q1 = 10,000 and Q3 = 20,000. Using the lecture's rule that whiskers are based on 1.5 x IQR, above which value is a price drawn as an outlier on the high side?

- A) 30,000
- B) 35,000
- C) 15,000
- D) 25,000

**211.** You need one figure that lets a reader compare the price distributions of seven car brands. Which choice follows the lecture's advice?

- A) Seven histograms layered on top of each other on one axes
- B) A row of box plots, one per brand, on a shared price axis
- C) One cumulative histogram of all seven brands pooled together
- D) A pie chart of each brand's share of the total sales value

**212.** The Washington Post chart "Ranking the Ivies" shows one horizontal box per university for annual earnings 10 years after starting school, with a "How to read" key. Select all statements that are true of this chart as shown in the lecture.  *(select all that apply)*

- A) The whisker lengths follow the 1.5 x IQR rule of the standard box plot
- B) The whiskers end in circles at the 10th and 90th percentiles
- C) The box runs from the 25th to the 75th percentile, with a line at the median
- D) Individual graduates beyond the whiskers are plotted as outlier points
- E) The universities are ordered from top earners down to bottom earners

**213.** The lecture contrasts how box plots of several categories are made in Matplotlib and in Seaborn. Select all correct statements.  *(select all that apply)*

- A) sns.boxplot(): adding hue= gives nested grouping within each category
- B) Matplotlib's .boxplot(x): pass the category column to hue=
- C) sns.boxplot(): the values must first be split into one list per category
- D) sns.boxplot(): name the x= and y= columns of the DataFrame given to data=
- E) Matplotlib's .boxplot(x): pass x as a list of distributions, one per category

**214.** df has one row per used car with columns price, brand and transmission (Manual or Automatic). What does this call draw?

```python
sns.boxplot(x='price', y='brand', hue='transmission', data=df)
```

- A) Horizontal boxes: for each brand, one box per transmission type in different colours
- B) Vertical boxes: one box per transmission type, with the brands listed in the legend
- C) Horizontal boxes: one box per brand, coloured by its most common transmission type
- D) Vertical boxes: for each price level, one box per brand in different colours

**215.** Which statements about violin plots match the lecture? Select all that apply.  *(select all that apply)*

- A) The usual violin shape is mirrored about its central axis
- B) Like box plots, violins are excellent for comparing multiple categories
- C) A violin is a smoothed version of a histogram
- D) A violin shows the cumulative count up to each value
- E) A violin hides the shape of the distribution, as a box plot does

**216.** Hyundai used-car prices have two distinct peaks. Which of these plots can reveal the two peaks, according to the lecture? Select all that apply.  *(select all that apply)*

- A) A histogram with a very coarse bin size
- B) A bar plot of the mean price
- C) A standard box plot
- D) A histogram with an appropriate bin size
- E) A violin plot

**217.** A National Geographic graphic draws, for each country, a smooth shape along a vertical time axis that bulges to the left in years when emigration is higher and to the right in years when immigration is higher. How does the lecture classify these shapes?

- A) As non-mirrored violin plots
- B) As stacked cumulative histograms
- C) As box plots with uneven whiskers
- D) As variable-width stacked bar plots

**218.** sns.violinplot(x='class', y='age', data=df) draws vertical violins, one per class. According to the lecture, how do you get horizontal violins instead?

- A) Swap the columns given to x= and y=
- B) Swap the columns given to x= and hue=
- C) Add the argument split=True to the call
- D) Add the argument multiple='dodge' to the call

**219.** A Seaborn violin plot of prices shows, inside the coloured shape, a thin dark bar with a small white mark near its middle. What is this, according to the lecture?

- A) A rug of the individual data points
- B) The histogram bin that has the highest count
- C) A miniature box plot drawn inside the violin
- D) An error bar for the mean of the distribution

**220.** df_nba has one row per trending NBA video. What do the bars and the small lines on top of them show in this plot?

```python
sns.barplot(x='trending_month', y='views', data=df_nba)
```

- A) Bar height is the number of videos in each month; the lines are standard deviations
- B) Bar height is the total views in each month; the lines are the monthly maximum
- C) Bar height is the mean views in each month; the lines are 95% confidence intervals
- D) Bar height is the median views in each month; the lines are the inter-quartile range

**221.** Which pandas expression reproduces the bar heights drawn by sns.barplot(x='trending_month', y='views', data=df_nba), as the lecture does to validate the plot?

- A) df_nba[['trending_month', 'views']].groupby('trending_month').mean()
- B) df_nba[['trending_month', 'views']].sort_values('views').head()
- C) df_nba[['trending_month', 'views']].groupby('views').mean()
- D) df_nba[['trending_month', 'views']].groupby('trending_month').count()

**222.** df_nba has one row per trending NBA video. Which call draws the number of videos that went trending in each month without any counting beforehand?

- A) sns.countplot(x='trending_month', data=df_nba)
- B) sns.histplot(x='views', data=df_nba)
- C) sns.barplot(x='trending_month', y='views', data=df_nba)
- D) sns.boxplot(x='trending_month', y='views', data=df_nba)

**223.** The same average monthly views of four channels are drawn twice: as a grouped bar plot with four bars per month (first call), and as a line plot with one line per channel and shaded bands (second call). Which statements reflect the opinion given in the lecture's notebook? Select all that apply.  *(select all that apply)*

```python
sns.barplot(x='trending_month', y='views', data=df, hue='channel_title')
sns.lineplot(x='trending_month', y='views', data=df, hue='channel_title')
```

- A) The line plot shows more clearly how the averages change month over month
- B) The line plot is weaker because it cannot show the uncertainty of the averages
- C) The bar plot is cluttered, which makes one channel's trend hard to follow
- D) The bar plot may be best for comparing channels within a single month
- E) The bar plot contains averages that the line plot leaves out

**224.** Select all correct statements about the stat= parameter of sns.histplot as described in the lecture.  *(select all that apply)*

- A) stat='density' normalizes so that the total area of the histogram is 1
- B) stat='count' must be requested explicitly because it is not the default
- C) stat='percent' normalizes so that the bar heights sum to 100
- D) stat='frequency' shows the running total of observations up to each bin
- E) stat='probability' normalizes so that the bar heights sum to 1

**225.** The second call adds stat='percent'. How do the two histograms differ, according to the lecture?

```python
sns.histplot(x='views', data=df_nba)
sns.histplot(x='views', data=df_nba, stat='percent')
```

- A) The second shows the running percentage of videos up to each bin
- B) The shape is the same; only the quantitative scale on the y-axis differs
- C) The second has 100 bins, one for each percentage point of the views
- D) The second swaps the axes, putting the percentages along the x-axis

**226.** df_two contains videos from two channels. By default (without multiple=) the two histograms would be layered over each other. What does multiple='stack' do instead?

```python
sns.histplot(x='views', data=df_two, hue='channel_title',
             bins=40, multiple='stack')
```

- A) Stacks one channel's bars on top of the other's within each bin
- B) Draws each channel's histogram in its own separate subplot
- C) Rescales every bin so the two channels together fill it to 1
- D) Places the two channels' bars side by side within each bin

**227.** In sns.histplot(x='views', data=df_nba, bins=60), what does the lecture say the bins= parameter can be given?

- A) A column name whose categories are used as the bins of the histogram
- B) A palette name that decides how many colours, and so bins, are drawn
- C) A number of bins only, because Seaborn always uses equal-width bins
- D) A number of bins, a list of bin edges, or one of the built-in automatic rules

**228.** A box plot of NBA video views per trending month shows a wide box and whiskers for February but very narrow distributions for March and December. What explanation does the lecture connect to the two narrow months?

- A) They have the smallest number of trending videos, as the earlier count plot showed
- B) They have the largest number of trending videos, so the values average out
- C) They were drawn with a smaller bin width than the other months
- D) They had their outliers removed by Seaborn before plotting

**229.** Select all correct statements about sns.violinplot arguments as used in the lecture's notebook.  *(select all that apply)*

- A) inner='quartiles' replaces the mini box plot with lines at the quartiles
- B) density_norm='width' makes every violin have the same area
- C) split=True draws two hue groups as the two halves of a single violin
- D) hue= cannot be combined with violin plots, only with box plots
- E) density_norm='count' scales each violin's width by its number of observations

**230.** df_two holds videos from exactly two channels. How does this plot differ from the same call without split=True?

```python
sns.violinplot(x='trending_quarter', y='views', data=df_two,
               hue='channel_title', split=True)
```

- A) Each quarter shows two full violins drawn side by side
- B) Each quarter shows one violin whose two halves are the two channels
- C) Each channel gets its own subplot with one violin per quarter
- D) Each violin is cut at its median and only the upper part is drawn

**231.** Select all correct statements about colour palettes in Seaborn as covered in the lecture.  *(select all that apply)*

- A) palette= in a plot call accepts a palette name, a palette object or a list of colours
- B) sns.color_palette() with no arguments returns the current palette
- C) Only named palettes can be used; individual colours cannot be specified
- D) sns.set_palette("Set1") sets a palette
- E) Of the plot functions in the notebook, only boxplot accepts palette=

**232.** The lecture first writes sns.boxplot(x='trending_month', y='views', data=df_nba, palette='hls'), which triggers a FutureWarning, and then uses the call below. Why are hue='trending_month' and legend=False added?

```python
sns.boxplot(x='trending_month', y='views', data=df_nba,
            palette='hls', hue='trending_month', legend=False)
```

- A) palette='hls' only works for numeric columns, and the legend converts them
- B) hue= is needed to compute the medians, and the legend would hide the outliers
- C) hue= sorts the months in order, and the legend would reverse that order
- D) Seaborn is moving to require hue= with palette=, and the legend would be redundant

**233.** The lecture's summary says most Seaborn plotting functions share the same syntax. Which set of parameters does it name?

- A) bottom=, height=, width= and hatch=
- B) x=, y=, bins=, stat= and multiple=
- C) x=, y=, data=, hue= and palette=
- D) labels=, explode=, rows= and columns=

**234.** df_two contains the videos of two channels. Select all that apply to the plot this call draws.  *(select all that apply)*

```python
sns.histplot(x='views', data=df_two, hue='channel_title', bins=40)
```

- A) The two channels' bars are stacked on top of each other
- B) The two histograms are layered over each other
- C) Two histograms are drawn, one per channel, in different colours
- D) The y-axis shows the percentage of videos in each bin
- E) The views axis is divided into 40 bins

**235.** df_nba has one row per video with a views column, and ax is a Matplotlib Axes. Which Seaborn call is the counterpart of ax.hist(df_nba.views, bins=60)?

- A) sns.countplot(x='views', data=df_nba)
- B) sns.boxplot(x='views', data=df_nba)
- C) sns.histplot(x='views', data=df_nba, bins=60)
- D) sns.barplot(x='views', data=df_nba)

**236.** df_two holds one row per trending video from two channels. Select all that apply to the plot this call draws.  *(select all that apply)*

```python
sns.boxplot(x='trending_month', y='views', data=df_two, hue='channel_title')
```

- A) The call needs a groupby per month and channel beforehand
- B) hue= is what adds the nested grouping by channel
- C) Each box summarises the distribution of views with its median and inter-quartile range
- D) The top of each box is the mean number of views
- E) Each month shows two boxes, one for each channel

**237.** df_nba has one row per trending NBA video. You want one violin per quarter, with wider violins for quarters that contain more videos. Which call does this, according to the lecture notebook?

- A) sns.violinplot(x='trending_quarter', y='views', data=df_nba, density_norm='width')
- B) sns.violinplot(x='trending_quarter', y='views', data=df_nba, inner='quartiles')
- C) sns.violinplot(x='trending_quarter', y='views', data=df_nba, split=True)
- D) sns.violinplot(x='trending_quarter', y='views', data=df_nba, density_norm='count')


## L8 Hierarchical plots

**238.** Which of these chart types appear on the lecture's overview slide of hierarchical plots? Select all that apply.  *(select all that apply)*

- A) Dendrogram
- B) Venn diagram
- C) Sunburst chart
- D) Violin plot
- E) Marimekko chart
- F) Waffle chart

**239.** Which statements about what pie charts are good for match the lecture? Select all that apply.  *(select all that apply)*

- A) It is visually easier to compare one or more parts against all than one part against another
- B) They are the best choice for ranking twenty or more categories
- C) They show the spread of a quantitative variable around its median
- D) They are used for part-to-whole comparisons
- E) They are not as good as bar plots for direct comparison between multiple items

**240.** A survey let each respondent tick several favourite sports. The results (football 60%, hockey 55%, tennis 40%) are drawn as a three-slice pie chart. What is wrong, in the lecture's terms?

- A) Three slices are too few, so a pie needs at least five parts to be valid
- B) The percentages are too similar, so a donut chart must be used instead
- C) The parts do not sum to 100% of one whole, so the pie is a corrupted plot
- D) The slices are not sorted by size, so the angles cannot be compared

**241.** A pie chart shows medal-winning athletes for five countries: USA 211, GER 150, GBR 130, RUS 103 and CHN 100. What share of the pie is the USA slice?

- A) About 21.1%
- B) About 25.0%
- C) About 30.4%
- D) About 42.2%

**242.** A pie chart shows medal-winning athletes for the top 20 countries, with many thin slices and crowded labels; next to it the same data is drawn as a sorted horizontal bar chart. Which statements match the lecture's discussion? Select all that apply.  *(select all that apply)*

- A) A bar chart may be better than a pie chart for comparing many items
- B) People gauge angles less easily than they gauge lengths
- C) The pie is invalid because 20 slices can no longer sum to 100%
- D) The pie is hard to interpret because there are so many parts to the whole
- E) The bar chart is worse because it hides which country is largest

**243.** A pie chart of sea turtle nests on a stretch of coast has one slice of 93% (Loggerheads) and two thin slices of 5% and 2%. Which message is this pie well suited to convey, as in the lecture?

- A) The two rare species have equal nest counts
- B) One species dominates the whole
- C) Nest numbers are rising over the season
- D) Nest counts vary widely between beaches

**244.** Which statements about donut charts match the lecture? Select all that apply.  *(select all that apply)*

- A) A donut chart is a "hollowed out" pie chart
- B) The hole in the centre encodes a second level of the hierarchy
- C) You read arc lengths instead of angles, but functionally it is no different from a pie
- D) The empty centre frees up space for other plot elements such as a title or legend
- E) Unlike a pie chart, its segments need not sum to 100%

**245.** How does the lecture define a sunburst chart?

- A) A Venn diagram whose circles are arranged around a common centre
- B) A donut chart extended with further rings to show hierarchical data
- C) A tree map whose rectangles are bent around a central circle
- D) A pie chart whose slices are pulled apart to highlight one category

**246.** A sunburst chart has a centre labelled Root, an inner ring with segments A, B and C, and an outer ring with segments A1, A2, B1, B2, C1 and C2. Select all statements that hold, according to the lecture.  *(select all that apply)*

- A) A, B and C together make up 100%
- B) The inner ring is tier 1 and holds the parents of the outer ring
- C) A1 and A2 together cover the same angle as A
- D) A1 and A2 may be placed anywhere along the outer ring
- E) The outer ring totals 200% because each parent is counted twice

**247.** Which statements about Venn diagrams match the lecture? Select all that apply.  *(select all that apply)*

- A) Each region's area must be proportional to the number of items in it
- B) The size of each contained area is usually not important
- C) They are particularly useful for showing intersections
- D) They use overlapping circles, or any other shape, to show relationships between items
- E) They become easier to read as more sets are added

**248.** A Venn diagram shows all possible intersections. Using the formula given in the lecture, how many regions does a Venn diagram of 5 sets have?

- A) 32
- B) 10
- C) 31
- D) 25

**249.** A diagram has four circles A, B, C and D. B and C each overlap A and each other; D overlaps only A, and there is no region where D meets B or C. How does the lecture classify this diagram?

- A) A Venn diagram, because every circle overlaps at least one other circle
- B) An Euler diagram, because it does not show all possible intersections
- C) A waffle chart, because every enclosed region counts as one unit
- D) A sunburst chart, because circle A acts as the parent of the others

**250.** A team wants a single Venn diagram of the overlaps among 7 customer segments. What objection does the lecture raise?

- A) It needs 127 regions, and Venn diagrams are hard to interpret beyond 2 or 3 sets
- B) It needs 49 regions, and Venn diagrams cannot be drawn for an odd number of sets
- C) It needs 14 regions, and each one must be drawn with an area equal to its count
- D) It needs 7 regions, which is too few to show any of the pairwise overlaps

**251.** Which statements about tree maps appear in the lecture? Select all that apply.  *(select all that apply)*

- A) Rectangles in a tier are always ordered left to right by value
- B) Rectangles must be scaled consistently
- C) A tree map can show only a single tier of categories
- D) The area of each rectangle is proportional to its value
- E) The tiling algorithm leaves less freedom to arrange items
- F) There is no meaningful sort order of values within each tier

**252.** In a tree map, a tile labelled "A3: 1%" is drawn as one of the largest rectangles, while a tile labelled "A2: 19%" is a thin sliver. What is the flaw, in the lecture's terms?

- A) The tiles within a tier are not sorted from largest to smallest
- B) The percentages of a tier are shown as labels instead of a legend
- C) The tiles of the same tier do not share exactly the same colour
- D) The rectangles are not scaled consistently with their values

**253.** A stock-market graphic shows hundreds of companies as rectangles grouped into industries, which are grouped into sectors. What does the lecture say about this chart type compared with a sunburst chart?

- A) It is better than a sunburst chart for showing many parts to the whole
- B) It shows intersections between sectors that a sunburst cannot show
- C) It shows each company's share more precisely because angles are used
- D) It is worse than a sunburst chart whenever there are two or more tiers

**254.** A tree map of university degree fields draws every tile in shades of green except one large tile, "No Bachelor's Degree", which is grey. Which design point does the lecture make with this example?

- A) Colour must always encode the tile's numeric value
- B) Grey tiles are excluded from the 100% total
- C) Each tier of a tree map needs its own colour
- D) Colour can be used to highlight particular tiles

**255.** A waffle chart is a 10 by 10 grid of equal squares coloured in three groups A, B and C. Which statements match the lecture? Select all that apply.  *(select all that apply)*

- A) A square's area grows with the value of its category
- B) A group's share can be found by counting its squares against the total
- C) Each square represents one unit
- D) Squares shared by two colours mark the intersection of two groups
- E) The three coloured groups together make up 100%

**256.** A waffle chart about AI-generated images of architects has 300 squares, one per image; 56 of them are coloured as "woman". What share does that group represent?

- A) About 23.6%
- B) About 5.6%
- C) About 56%
- D) About 18.7%

**257.** According to the lecture notebook, how do waffle maps relate to tree maps?

- A) They are similar, but show how the categories of an item intersect with each other
- B) They are similar, but show the percentages of how an item breaks down into categories
- C) They are identical, except that waffle maps require two or more tiers of hierarchy
- D) They are unrelated, because waffle maps show distributions of a quantitative variable

**258.** The lecture labels the parts of a dendrogram (a tree diagram). Select all correct statements.  *(select all that apply)*

- A) The lines that connect the nodes are called tiers
- B) The end items with no children are the leaves (leaf nodes)
- C) Nodes between root and leaves are intermediate nodes
- D) The leaves are the nodes that have the most children
- E) The single top node that everything descends from is the root node

**259.** A graphic branches from broad skill areas (such as "business administration") to narrower ones and finally to individual skill clusters; at the end of each final branch is a horizontal bar whose length shows demand for that skill cluster. How does the lecture read this design?

- A) A Venn diagram whose overlaps are drawn as branches
- B) A dendrogram whose leaves are combined with a bar plot
- C) A tree map whose tiles are stretched into long strips
- D) A sunburst chart that has been cut open and unrolled

**260.** You must show the class hierarchy of a software library: packages contain sub-packages, which contain classes. There are no quantities, only which item belongs under which. Which chart from the lecture fits best?

- A) A waffle chart
- B) A Venn diagram
- C) A dendrogram
- D) A pie chart

**261.** The lecture notebook builds its hierarchical plots on Matplotlib, mostly with external libraries. Which pairings are correct? Select all that apply.  *(select all that apply)*

- A) Matplotlib itself (ax.pie): pie charts
- B) squarify: tree maps
- C) PyWaffle: waffle charts
- D) Seaborn (sns.pieplot): pie charts
- E) squarify: Venn diagrams
- F) matplotlib_venn: Venn diagrams

**262.** df has one row per athlete entry in an Olympic event, with columns such as ID, NOC, Year and Medal (empty when no medal was won). Which rows does this line keep?

```python
df = df[(df.Year == 2016) & (df.Medal.notna())]
```

- A) Entries from any Games in which a medal was won
- B) Entries from the 2016 Games in which a medal was won
- C) Entries from the 2016 Games in which no medal was won
- D) Entries from 2016, or entries with a medal in any year

**263.** df holds the medal-winning entries of one Olympic Games, and an athlete who won several medals appears in several rows. Why does the chain below call drop_duplicates() before grouping?

```python
counts = (df[['NOC', 'ID']].drop_duplicates()
          .groupby('NOC').count()
          .sort_values(by='ID', ascending=False).reset_index())
```

- A) So that athletes without a medal are removed from the data
- B) So that each country appears only once in the sorted result
- C) So that the count() step returns medals instead of athletes
- D) So that each athlete is counted only once in their country's total

**264.** counts has one row per country with the columns NOC and ID (number of medal-winning athletes), sorted largest first with index 0, 1, 2, ... Select all correct statements about df2 after these two lines.  *(select all that apply)*

```python
df2 = counts.head(8).copy()
df2.loc[8, :] = ["Other", counts['ID'][8:].sum()]
```

- A) The values in df2 no longer add up to the total over all countries
- B) The "Other" value is the total of all countries outside the top 8
- C) The "Other" value is the count of the ninth country only
- D) It keeps the 8 countries with the most medal-winning athletes
- E) It gains a ninth row labelled "Other"

**265.** df2 has nine rows with a country code in NOC and an athlete count in ID; the last row is "Other". Select all that apply to this call.  *(select all that apply)*

```python
fig, ax = plt.subplots(figsize=(9, 6))
ax.pie(df2.ID, labels=df2.NOC,
       explode=[0, 0, 0, 0, 0, 0, 0, 0, 0.1], labeldistance=0.7)
```

- A) explode sets the last wedge's share of the pie to 10%
- B) The ninth wedge ("Other") is pulled outward from the rest of the pie
- C) The wedges are re-sorted automatically from largest to smallest
- D) The labels are drawn inside the pie, at 0.7 of the radius
- E) Each wedge's size is proportional to its value in df2.ID

**266.** squarify has been imported. df2 has a country code in NOC and an athlete count in ID. Select all that apply to this code.  *(select all that apply)*

```python
fig, ax = plt.subplots(figsize=(9, 6))
squarify.plot(df2.ID, label=df2.NOC,
              color=sns.color_palette('Set3'), ax=ax)
ax.set_xticks([])
ax.set_yticks([])
```

- A) The two set_*ticks([]) calls remove the tick marks from both axes
- B) Each country gets a rectangle sized according to its value in df2.ID
- C) squarify.plot creates a new figure and ignores ax
- D) The rectangles are grouped into two tiers of hierarchy
- E) sns.color_palette('Set3') supplies the list of colours for the rectangles
- F) The rectangles together fill the whole plotting area

**267.** A single squarify.plot call draws one level of rectangles. According to the lecture notebook, how is hierarchy added to such a tree map?

- A) By nested calls to squarify that subdivide each rectangle
- B) By passing rows= and columns= to arrange the tiers in a grid
- C) By calling ax.pie on each rectangle after the plot is drawn
- D) By passing a hue= column that names the parent of each item

**268.** How many squares does the waffle grid drawn by this call contain?

```python
fig, ax = plt.subplots(figsize=(7, 5))
Waffle.make_waffle(ax=ax, rows=30, columns=26,
                   values=df2.ID, labels=df2.NOC.to_list(),
                   vertical=True, cmap_name='Set3')
```

- A) 300
- B) 780
- C) 100
- D) 56

**269.** df2 has a country code in NOC and an athlete count in ID. Select all correct statements about the arguments in this call.  *(select all that apply)*

```python
Waffle.make_waffle(ax=ax, rows=30, columns=26,
                   values=df2.ID, labels=df2.NOC.to_list(),
                   title={'label': 'Medal-Winning Athletes, 2016', 'loc': 'left'},
                   vertical=True, cmap_name='Set3')
```

- A) ax= draws the waffle chart onto an existing Matplotlib Axes
- B) values= gives each category's quantity, which sets its number of squares
- C) cmap_name= sets the number of squares in each row of the grid
- D) labels= gives the category names shown in the legend
- E) rows= and columns= set the dimensions of the grid of squares
- F) values= must already be percentages that sum to exactly 100

**270.** matplotlib_venn is imported as venn, as in the lecture notebook, and df has one row per athlete entry with columns ID and Year. Select all that apply to the diagram this code draws.  *(select all that apply)*

```python
athletes2016 = set(df[df.Year == 2016].ID)
athletes2012 = set(df[df.Year == 2012].ID)
venn.venn2(subsets=(athletes2016, athletes2012),
           set_labels=('2016', '2012'))
```

- A) The overlapping region stands for athletes who competed at both Games
- B) set_labels supplies the names written beside the two circles
- C) The part of the '2016' circle outside the overlap stands for athletes in 2016 but not 2012
- D) venn2 only works if the two sets contain the same number of IDs
- E) The overlapping region stands for countries that sent athletes to both Games

**271.** matplotlib_venn is imported as venn, as in the lecture notebook. a16, a12 and a08 are Python sets of athlete IDs for three Olympic Games. Which call draws the three-set diagram on an existing Axes ax, as the lecture does?

- A) squarify.plot([a16, a12, a08], label=('2016', '2012', '2008'), ax=ax)
- B) venn.venn3(subsets=(a16, a12, a08), set_labels=('2016', '2012', '2008'), ax=ax)
- C) venn.venn2(subsets=(a16, a12, a08), set_labels=('2016', '2012', '2008'), ax=ax)
- D) ax.pie([a16, a12, a08], labels=('2016', '2012', '2008'))

**272.** In the lecture notebook the athlete IDs of one Games are wrapped in set(...) before being passed to the Venn function, and the notebook checks that len(set(df[df.Year == 2012].ID)) equals len(df[df.Year == 2012].ID.drop_duplicates()). What does this show about the set?

- A) It holds each athlete ID once, even if the athlete has several rows
- B) It holds the IDs sorted from the lowest number to the highest
- C) It holds each athlete ID once per event that the athlete entered
- D) It holds only the IDs of athletes who also competed in 2016

**273.** A company's cloud storage is split among 6 departments, and each department's share is split among dozens of project folders, several hundred parts in all. You want one static chart of how the whole is divided. Which choice follows the lecture's advice?

- A) A sunburst chart with folders in the inner ring and departments outside
- B) A Venn diagram with one circle for each of the 6 departments
- C) A tree map with departments as tier 1 and folders as tier 2
- D) A pie chart with one slice for each of the several hundred folders

**274.** df2 has a country code in NOC and an athlete count in ID. The pie should size each wedge by the athlete count and label it with the country code. Which call does this?

- A) ax.pie(df2.NOC, df2.ID)
- B) ax.pie(labels=df2.NOC, explode=df2.ID)
- C) ax.pie(df2.NOC, labels=df2.ID)
- D) ax.pie(df2.ID, labels=df2.NOC)

**275.** df20 holds the top 20 countries with a country code in NOC and a count of medal-winning athletes in ID. The lecture judges a 20-slice pie of this data hard to read. Which Matplotlib call draws the kind of chart the lecture marks as the better alternative?

- A) ax.barh(df20.NOC, df20.ID)
- B) ax.hist(df20.ID, bins=20)
- C) ax.pie(df20.ID, labels=df20.NOC, labeldistance=0.7)
- D) ax.boxplot(df20.ID)

**276.** df has one row per athlete entry at the Olympics, and ID identifies the athlete. What does this expression return?

```python
df.ID.value_counts()
```

- A) For each athlete ID, the number of medals the athlete won
- B) The number of distinct athlete IDs found in the data
- C) For each athlete ID, the number of rows in which it appears
- D) The athlete IDs sorted from the smallest to the largest

**277.** In the lecture's Waffle.make_waffle(...) call, what does this argument do?

```python
title={'label': 'Number of Medal-Winning Athletes at the 2016 Olympics',
       'loc': 'left'}
```

- A) Labels the first category and draws it in the left column
- B) Sets the legend's heading and places the legend on the left
- C) Names the output file and saves it to a folder called left
- D) Sets the chart's title text and aligns it to the left

**278.** matplotlib_venn is imported as venn, as in the lecture notebook, and the three athletes variables are Python sets of athlete IDs. Select all that apply to this code.  *(select all that apply)*

```python
fig, ax = plt.subplots(figsize=(9, 6))
venn.venn3(subsets=(athletes2016, athletes2012, athletes2008),
           set_labels=('2016', '2012', '2008'), ax=ax)
ax.set_title('Olympics')
```

- A) The diagram shows which of the three Games had the most medals
- B) venn3 opens its own new figure, leaving ax empty
- C) ax.set_title works because ax is an ordinary Matplotlib Axes
- D) The Venn diagram is drawn on the existing Axes ax
- E) The diagram has three circles labelled 2016, 2012 and 2008

**279.** df2 has nine rows (a country code in NOC, an athlete count in ID). A student wants only the last wedge pulled out of the pie and writes this call, which raises an error. What is the cause?

```python
ax.pie(df2.ID, labels=df2.NOC, explode=[0, 0, 0.1])
```

- A) explode only accepts whole numbers, so 0.1 is not a valid offset
- B) explode needs one offset per wedge, so nine values rather than three
- C) explode= and labels= cannot both be given in the same ax.pie call
- D) labels= cannot take a DataFrame column, only a plain Python list

**280.** squarify has been imported and matplotlib_venn is imported as venn, as in the lecture notebook. df2 has a country code in NOC and an athlete count in ID, and ax.pie(df2.ID, labels=df2.NOC) draws it as a pie. Which call draws the same data as a tree map on ax?

- A) squarify.plot(df2.ID, label=df2.NOC, ax=ax)
- B) venn.venn2(subsets=(df2.ID, df2.NOC), ax=ax)
- C) Waffle.make_waffle(ax=ax, rows=30, columns=26, values=df2.ID)
- D) squarify.plot(df2.NOC, label=df2.ID, ax=ax)


## L9 Visualization design process

**281.** Lecture 9 opens with Eisenhower's line "Plans are useless, but planning is indispensable." Which reading best fits how the lecture goes on to describe a visualization design process?

- A) Planning is wasted effort in visualization, so it is better to start charting and see what emerges
- B) Planning matters only for large team projects, while solo work can rely on intuition alone
- C) A fixed plan rarely survives the project, but the thinking done while planning still guides your decisions
- D) A written plan should be followed exactly, because deviating from it is what makes projects fail

**282.** A slide shows four circles in a row labelled Spark of Curiosity, Wrangling Data, Experimentation and Finished Product / Deliverable. Black arrows link each circle to the next, and blue arrows curve back from later circles to earlier ones (for example from Experimentation back to Wrangling Data and to Spark of Curiosity). What is the diagram saying about the design process?

- A) The blue arrows mark mistakes, so a well-run project should not contain any of them at all
- B) The stages are strictly sequential, and a stage is never revisited once it has been finished
- C) The stages can be done in any order, since no stage depends on the one that comes before it
- D) The stages have a forward order, but you often loop back to earlier stages as you learn more

**283.** According to the lecture, "perfect does not exist in data visualization" because you will always have constraints. Which of the following constraints does the lecture name? Select all that apply.  *(select all that apply)*

- A) The audience's knowledge of the subject
- B) A ban on revisiting earlier decisions
- C) A shortage of suitable chart types
- D) Deadlines or time restrictions
- E) Technical limitations
- F) Shortcomings in the data

**284.** How does the lecture characterise a visualization design process?

- A) A framework for thinking and decision-making, not instructions followed without thought
- B) A set of software templates that removes the need to make any design decisions
- C) A fixed checklist of steps that produces the same kind of chart for every dataset
- D) A formal sign-off procedure that stakeholders use to approve a finished chart

**285.** Which of the following does the lecture give as reasons for working with a design process? Select all that apply.  *(select all that apply)*

- A) Great solutions do not happen by chance, so it helps avoid chaotic and confused working practices
- B) The quality of decision-making determines whether a visualization succeeds or fails
- C) It lets you postpone thinking about the audience until the design has been finished
- D) It guarantees that the final visualization will be free of any compromise or constraint
- E) It organizes activities into manageable chunks so the right things are tackled in the right order

**286.** The lecture presents the visualization design process as four numbered stages. Which sequence is correct?

- A) Working with data; formulating your brief; developing the design solution; establishing your editorial thinking
- B) Formulating your brief; working with data; establishing your editorial thinking; developing the design solution
- C) Establishing your editorial thinking; formulating your brief; working with data; developing the design solution
- D) Formulating your brief; establishing your editorial thinking; working with data; developing the design solution

**287.** Which pairings of a design-process stage with its description match the lecture? Select all that apply.  *(select all that apply)*

- A) Working with data: gathering, handling and preparing
- B) Working with data: implementing and delivering
- C) Establishing your editorial thinking: defining your story and what you will show your audience
- D) Developing the design solution: planning, defining and initiating your project
- E) Formulating your brief: planning, defining and initiating your project

**288.** The lecture lists six elements of a good design process. Which of the following are on that list? Select all that apply.  *(select all that apply)*

- A) Time management
- B) Documentation
- C) Automation
- D) Discipline
- E) Adaptability
- F) Perfectionism

**289.** The lecture says following an approach "reduces the randomness" of your work. How does it describe the mechanism?

- A) It breaks key stages into a connected system of thinking that leads you incrementally towards a solution
- B) It limits the chart types you may consider, so that there are fewer options to choose between
- C) It removes the need to decide how a project should start or when it has actually been finished
- D) It replaces your own judgement with fixed rules that apply in the same way to every dataset

**290.** Two weeks into a project the client revises the requirements and supplies an extra dataset. According to the lecture, what does a good design process offer in this situation?

- A) It requires the work to restart from the very first stage whenever any of the requirements are changed
- B) It advises declining data that arrives late, so that the timeline agreed at the start can be protected
- C) It cushions the impact and gives direction, so you can pivot, revisit decisions or redo activities without chaos
- D) It tells you to hold to the original plan, since changing direction wastes the work that is already done

**291.** According to the lecture, how does following a process support time management?

- A) It removes deadlines by letting the project run until the design is perfect
- B) It moves all of the design work into the final days before the deadline
- C) It guarantees that each of the activities will take the same amount of time
- D) It helps you anticipate how much time to allocate to the different activities

**292.** The lecture says to record the sources of the data you are using (attributions). Which details does it list for a source? Select all that apply.  *(select all that apply)*

- A) Source or link
- B) License or usage terms
- C) Number of rows in the file
- D) Dataset name
- E) Chart type used to plot it
- F) Date accessed

**293.** Which of these documentation habits does the lecture recommend during a project? Select all that apply.  *(select all that apply)*

- A) Make notes on goals and next steps
- B) Delete early sketches once a design is chosen
- C) Keep a log of the assumptions you have made
- D) Document only at the end, when the result is known
- E) Write down your plan for the project

**294.** A designer has spent ten days on an elaborate chart. Test readers cannot understand it, but the designer keeps polishing it because so much effort has already gone in. Which trap does the lecture name for this behaviour?

- A) Scope creep
- B) Sunk cost fallacy
- C) Confirmation bias
- D) Survivorship bias

**295.** Which statements reflect the lecture's advice on discipline in the design process? Select all that apply.  *(select all that apply)*

- A) Do not be stubborn: avoid falling victim to the sunk cost fallacy
- B) Never drop a design once stakeholders have seen an early draft of it
- C) Do not be precious: when something is not working, learn to kill it
- D) Discipline means keeping to the first idea until the deadline arrives
- E) Pouring time into a failing design prevents you from pursuing other ideas

**296.** Which of the following are part of the lecture's guidance on reflecting on your process? Select all that apply.  *(select all that apply)*

- A) Avoid discussing your approach with peers or mentors
- B) Learn from how others do what they do
- C) Reflect only when a project has clearly failed
- D) Identify what worked well and is worth keeping
- E) If part of the process does not work for you, change it

**297.** Which statement about why visualizations are made is consistent with the lecture's section on formulating the brief?

- A) They are created whenever data is available, since data on its own justifies a chart
- B) They are created to tell the story in the data, because there is a need to hear that story
- C) They are created mainly to show the range of chart types the designer can produce
- D) They are created first, and a reason for them is found once the result has been seen

**298.** A manager asks: "Can you make a bar chart of monthly sign-ups?" and clearly expects a specific result. What does the lecture advise before building it?

- A) Decline the request until the manager supplies a written specification for the chart
- B) Build exactly the chart requested, because the requester always knows the best form for it
- C) Choose a more advanced chart type, since the result that is expected is rarely interesting
- D) Ask why they want it, so you understand the root desire and can develop the correct solution

**299.** The lecture frames a project's circumstances with three questions. Which of the following are among them? Select all that apply.  *(select all that apply)*

- A) What are your deliverables?
- B) Which colour palette do you prefer?
- C) Which plotting library is most popular?
- D) What constraints are you working under?
- E) Who are the people involved?

**300.** In the lecture's breakdown of the people involved in a project, who are the stakeholders?

- A) People who work with you to create the visualization
- B) People who will view and use the finished visualization
- C) People who have a vested interest in the project and its outcomes
- D) People who collected the raw data used in the project

**301.** In the lecture's breakdown of people involved in a project, which points are listed under the audience? Select all that apply.  *(select all that apply)*

- A) They will use the visualization to learn, make decisions or take action
- B) They collaborate on ideas, analysis and design
- C) They have different levels of domain knowledge and technical expertise
- D) They have different needs and interests
- E) They define the goals and success criteria
- F) They provide the resources for the project

**302.** A chart must follow the company's style guide, remain readable for people with colour vision deficiencies, and fit on a single slide. In the lecture's four constraint categories, where do these belong?

- A) Design
- B) Technological
- C) Timescales
- D) Pressures

**303.** Which of the following does the lecture list as technological constraints? Select all that apply.  *(select all that apply)*

- A) Platform requirements such as web, mobile or offline
- B) Time for review and feedback
- C) Hardware limitations such as memory or device compatibility
- D) Stakeholder expectations and demands
- E) Available software and tools
- F) Security and data privacy restrictions

**304.** A team must decide whether its output is a one-off report, a monthly update or a continuously refreshed dashboard. Which of the lecture's four questions about deliverables is this?

- A) How many deliverables are you making?
- B) How frequently will you need to produce your deliverables?
- C) On what medium will your visualization(s) be displayed?
- D) In what setting will your work be viewed?

**305.** How does the lecture summarise what editorial thinking is about?

- A) Deciding which software to use before looking at the data
- B) Deciding how you will build it, not what you will show
- C) Deciding who approves the design, not what it contains
- D) Deciding what you will show, not how you will build it

**306.** Which of the following are the steps the lecture gives for taking an editorial perspective? Select all that apply.  *(select all that apply)*

- A) Identify key messages from your analysis results
- B) Keep it focused by editing out less important details
- C) Pick the chart type before deciding on the message
- D) Show every analysis you ran so that nothing is hidden
- E) Choose the analyses and information that best support your message

**307.** The lecture describes editorial thinking through angle, frame and focus. Which definitions match the lecture? Select all that apply.  *(select all that apply)*

- A) Angle: the viewpoint or story you take
- B) Focus: the viewpoint or story you take
- C) Frame: the boundaries and context you show
- D) Angle: the boundaries and context you show
- E) Focus: the key part of the data you highlight

**308.** A dataset has sales for 20 items. The designer decides to plot only the top 10 and to set the axis scale so that one extreme outlier is excluded. Which editorial decision is this, and what does the lecture say is its key motive?

- A) Frame; the key motive of proper framing is to remove clutter
- B) Tone; the key motive is to create an emotional impact
- C) Angle; the key motive is to pick the story that is being told
- D) Focus; the key motive is to add emphasis by using colour

**309.** Two versions of a "Sales by Product" bar chart are shown. In the first, all ten bars are the same blue. In the second, the bars are grey except the tallest, which is red with the note "Highest sales", and one low bar, which is blue with the note "Lowest sales". Which editorial concept does the second version apply?

- A) Frame: choosing which items to include and which items to leave out
- B) Angle: choosing which analysis to present from several possible ones
- C) Focus: emphasis placed on certain items using colour, size or annotations
- D) Relevancy: linking the chart back to the audience's original question

**310.** Which statement correctly contrasts framing and focus as the lecture puts it?

- A) Framing balances the clutter of your content; focus balances the volume of your chosen content
- B) Framing chooses the story that is told; focus chooses the audience that is going to hear it
- C) Framing balances the volume of your content; focus balances the clutter of your chosen content
- D) Framing sets the colours used in the chart; focus sets the limits of each of the chart's axes

**311.** The lecture remarks that taking 100 photographs on holiday does not mean you should show them all. Which point about the angle does this illustrate?

- A) The more views a visualization includes, the more relevant it becomes to its audience
- B) Every analysis that was run should appear, so the audience can see all of the work
- C) Many analyses may be interesting, but you choose the ones that best support the story
- D) The angle is set by the chart type, so only one analysis is ever possible for a dataset

**312.** The lecture shows two graphics made from Forbes' list of the world's 100 highest-paid athletes. One is a sorted horizontal bar chart of pay in which the top bar is far longer than the rest. The other is a grid of 100 athlete photos under the heading Male beside an empty black panel under the heading Female. What do the two graphics demonstrate?

- A) The two graphics differ only in their colours, and both of them tell exactly the same story
- B) The same data can be shown from different angles, each one supporting a different story
- C) A bar chart is always the more relevant choice whenever the data being shown is quantitative
- D) The second graphic is wrong, because it leaves out the pay values of the athletes entirely

**313.** Which statements about relevancy match the lecture? Select all that apply.  *(select all that apply)*

- A) A relevant visualization is one that is useful to your audience
- B) Relevance increases with the number of data points that are shown
- C) Relevancy is your why: it connects to the originating curiosity that drove the work
- D) To check it, ask whether the visualization helps answer the original question
- E) Just turning data into a visualization is enough to make it relevant

**314.** The originating curiosity is "Which products contribute most to sales?" Chart A, titled "Sales by Product", shows one bar for each of 20 products and nothing else. Chart B, titled "Top 5 Products Drive 70% of Sales", shows the five largest products, a note that together they make up 70% of sales, and a grey "Others" bar. How does the lecture judge the two charts?

- A) Both charts are equally relevant, since they are both drawn from the same sales data
- B) Chart B is less relevant, because grouping products into Others hides information
- C) Chart A is more relevant, because it keeps every single product visible to the audience
- D) Chart A just shows the data and has little relevance; Chart B directly answers the question

**315.** The lecture draws relevancy as the overlap of two circles in a Venn diagram. What are the two circles?

- A) What you find interesting yourself, and what your software makes easy to draw
- B) What is useful for your audience to understand, and what is possible for you to show
- C) What the data contains in total, and what the chosen chart type can encode
- D) What the stakeholders expect to see, and what the deadline allows you to build

**316.** The lecture says viewers typically go through three phases of understanding. What is the order?

- A) Perceiving, then interpreting, then comprehending
- B) Perceiving, then comprehending, then interpreting
- C) Comprehending, then perceiving, then interpreting
- D) Interpreting, then perceiving, then comprehending

**317.** Which of these viewer questions does the lecture place in the perceiving phase? Select all that apply.  *(select all that apply)*

- A) Which features are unexpected?
- B) What do I see?
- C) How is the data represented?
- D) What data is shown?
- E) What does it mean to me?
- F) What do I now do with this?

**318.** Which viewer question belongs to the comprehending phase in the lecture's three phases of understanding?

- A) What features are observable?
- B) Which features are important?
- C) How is the data represented?
- D) What have I learned?

**319.** A viewer looks at a line chart on a subject they know nothing about. They can say that the line starts near 75 in 1960 and falls to about 20 by 2020 with a spike around 2001, and that a darker line is a moving average while a lighter line shows individual measurements. They cannot say what any of this means. In the lecture's terms, which phase has the viewer completed?

- A) Interpreting and comprehending both
- B) Interpreting, but not yet perceiving
- C) Perceiving, but not yet interpreting
- D) Comprehending, but not yet interpreting

**320.** The lecture quotes: "One person's 'wow' is another person's 'I knew that' is another person's 'I don't care.'" What point does this make?

- A) Different chart types suit different datasets, so one design cannot work for all of the data
- B) Different designers reach different answers, so a chart's accuracy is a matter of opinion
- C) Different colours provoke different emotions, so palettes must be tested with every viewer
- D) Different viewers bring different perspectives, so they comprehend the same chart differently

**321.** According to the lecture, over which parts of a viewer's understanding does the designer have control?

- A) All three of the phases equally, provided that the chart has been annotated well enough
- B) None of the phases at all, since understanding depends entirely on the individual viewer
- C) How they perceive and interpret it, with only limited control over how they comprehend it
- D) How they comprehend it, with only limited control over how they perceive and interpret it

**322.** The lecture names two key design characteristics that the designer influences. Which pairing, with its options, is correct?

- A) Medium (static or interactive) and setting (print or screen)
- B) Experience (exploratory or explanatory) and tone (reading or feeling)
- C) Experience (reading or feeling) and tone (exploratory or explanatory)
- D) Angle (exploratory or explanatory) and frame (reading or feeling)

**323.** Which statements describe explanatory visualizations as presented in the lecture? Select all that apply.  *(select all that apply)*

- A) Viewers are guided to the message by a focus on specific elements
- B) They often assume the audience knows more than the creator
- C) They are for when you have something to say
- D) They carry an observation or take-away message for the viewer to interpret
- E) Most visualizations you will make are of this kind
- F) The responsibility for interpretation rests on the user

**324.** Which statements describe exploratory visualizations as presented in the lecture? Select all that apply.  *(select all that apply)*

- A) They help the viewer discover and form their own interpretations
- B) They guide every viewer to the same conclusion by annotation
- C) They may not indicate what is significant or have a defined conclusion
- D) They are characterised by a single take-away message
- E) They often rely on interactive elements to explore or filter the visuals

**325.** A sales dashboard has a region dropdown, a year slider and product-category checkboxes that update a line chart, a bar chart and a map. It has no annotations or headline finding. Which experience does this offer, in the lecture's terms?

- A) Exploratory: users filter and compare to find patterns relevant to their own questions
- B) Reading: users are told the size of one specific value by means of an annotation
- C) Feeling: users get an emotional impression without being able to read any values
- D) Explanatory: users are led to one take-away message that the designer has chosen

**326.** Which statements about the reading tone match the lecture? Select all that apply.  *(select all that apply)*

- A) It aims for an at-a-glance impression rather than precise values
- B) It is intended for stories about inherently imprecise concepts
- C) Design choices make it easier to determine the magnitude of values and the relationships between them
- D) It is ubiquitous in scientific and analytic plots
- E) Most visualizations you make will likely have a reading tone
- F) It emphasises answering the question: what is the size of that value?

**327.** A choropleth map shades regions from light to dark by the share of people reporting mental health distress. Viewers get a quick sense of where levels are high, but exact values are hard to read. In the lecture's terms this is an example of which tone, and why?

- A) Explanatory tone: it guides the viewer with a highlighted take-away bar
- B) Feeling tone: it imparts a general sense of the major patterns at a glance
- C) Exploratory tone: it leaves the user to filter the data interactively
- D) Reading tone: it makes the magnitude of each value easy to determine

**328.** According to the lecture, in which situations might a feeling tone be appropriate? Select all that apply.  *(select all that apply)*

- A) Readers must compare exact magnitudes across categories
- B) The subject relates to inherently imprecise concepts
- C) You do not want the subject viewed just through its data
- D) The goal is to answer what the size of each value is
- E) There are strong emotions attached to the story

**329.** A chart plots the average income of the top 1% on the x axis against the average income of the bottom 90% on the y axis, with one labelled point per year joined in order. Two notes with arrows are printed on it: "Between 1930 and 1970s, only the bottom 90% saw their incomes rise" beside a vertical run of points, and "After 1980, only the top 1% saw their incomes rise" beside a horizontal run. In the lecture's terms, what do the notes do?

- A) They give the chart an exploratory experience, leaving viewers to find their own message
- B) They change the chart's frame, by removing the years that fall outside the two runs
- C) They give the chart an explanatory experience, guiding viewers to a take-away message
- D) They change the chart's tone to feeling, by hiding the values on both of the axes

**330.** A visualization of immigration draws a country's history as the cross-section of a tree trunk: each ring is a decade, rings are coloured by the immigrants' region of origin, and thicker growth means more arrivals. Exact numbers cannot be read from it. Which tone does the lecture use this kind of work to illustrate?

- A) Reading tone, as it is the standard form for analytic plots
- B) Reading tone, making each value's magnitude easy to determine
- C) Feeling tone, since it lets viewers filter the data themselves
- D) Feeling tone, giving a general sense of the major patterns


## L10 Flow plots

**331.** Which two chart types does Lecture 10 introduce as flow plots?

- A) Sankey diagrams and chord diagrams
- B) Radar plots and polar plots
- C) Strip plots and swarm plots
- D) Treemaps and sunburst charts

**332.** Lecture 10 begins with a recap slide that groups the charts covered so far. On that slide, which chart types appear in both the hierarchy group and the part-to-whole group? Select all that apply.  *(select all that apply)*

- A) Dendrogram
- B) Venn diagram
- C) Sunburst
- D) Waffle
- E) Treemap
- F) Donut

**333.** In a Sankey diagram, how is the size of a flow between two nodes encoded?

- A) By the height of the node label, which grows with the flow value
- B) By the colour saturation of the link, with darker meaning larger
- C) By the thickness of the link, which is proportional to the flow value
- D) By the length of the link, which is proportional to the flow value

**334.** The lecture introduces Sankey diagrams with Minard's 1869 map of the French army's Russian campaign of 1812 to 1813. A wide tan band leaves the Niemen river and narrows on the way to Moscow; a black band returns and becomes very thin. What does the changing width of the bands represent?

- A) The number of men remaining in the army at each point
- B) The temperature recorded on each day of the retreat
- C) The distance marched between each pair of towns
- D) The speed at which the army moved at each point

**335.** The lecture shows the "original" Sankey diagram by Matthew Sankey. What did it depict?

- A) The movement of trade goods between the main ports of Great Britain
- B) The losses of Napoleon's army over the course of the Russian campaign
- C) The migration of people between continents during the nineteenth century
- D) The thermal efficiency of steam engines, as flows of energy through the plant

**336.** A slide shows an energy Sankey diagram with energy sources as nodes on one side and the uses of that energy on the other, joined by bands. Which statements match the lecture's annotations on this diagram? Select all that apply.  *(select all that apply)*

- A) Link colour must encode the flow value on a sequential scale
- B) It is a two-sided parallel display, with inputs on one side and outputs on the other
- C) The layout should try to minimise the crossing of flows
- D) Link thickness is proportional to the flow value
- E) Nodes must be sorted alphabetically from top to bottom

**337.** Which statements describe how Sankey diagrams are built with Matplotlib, according to the lecture and notebook? Select all that apply.  *(select all that apply)*

- A) Nodes are inferred from a list of (source, target, value) tuples
- B) The whole diagram is described by a single adjacency matrix
- C) They are built layer by layer, with one .add() call per layer of flow
- D) Later layers are joined to earlier ones with prior= and connect=
- E) They are created with the Sankey class

**338.** Which import gives access to Matplotlib's own Sankey class, as used in the lecture notebook?

- A) from sankeyflow import Sankey
- B) from matplotlib.sankey import Sankey
- C) from mpl_chord_diagram import Sankey
- D) from matplotlib.pyplot import Sankey

**339.** This list is later passed as flows= to the .add() method of a Matplotlib Sankey object. Why are the second and third values multiplied by -1?

```python
incoming08 = len(athletes2008)
out_continue08 = len(athletes2008.intersection(athletes2012))
outgoing08 = len(athletes2008.difference(athletes2012))
flows08 = [incoming08, -1 * out_continue08, -1 * outgoing08]
```

- A) Negative values mark flows that should be left out of the final diagram
- B) Negative values are drawn in a contrasting colour to the positive values
- C) Negative values are drawn below the trunk and positive values above it
- D) Positive values are inflows and negative values are outflows of the layer

**340.** athletes2008 and athletes2012 are Python sets of athlete IDs. Which statements about the code are correct? Select all that apply.  *(select all that apply)*

```python
a = len(athletes2008.intersection(athletes2012))
b = len(athletes2008.difference(athletes2012))
c = len(athletes2012.difference(athletes2008))
```

- A) a counts athletes who competed in both 2008 and 2012
- B) b counts athletes who competed in 2008 but not in 2012
- C) b and c are always equal, because difference is symmetric
- D) c counts athletes who were new in 2012, not having competed in 2008
- E) a + b equals the number of athletes who competed in 2012

**341.** In the lecture's Olympic athletes example, 10,899 athletes competed in 2008. Of these, 2,295 competed in 2008 and 2012 only, 1,286 competed in 2008, 2012 and 2016, and 303 competed in 2008 and 2016 but not 2012. What is the size of the "continuing" outflow from the 2008 layer into the 2012 layer?

- A) 3,884
- B) 1,589
- C) 3,581
- D) 2,295

**342.** In the notebook the flows are athlete counts of around 10,000. What is the purpose of scale=0.001 here?

```python
sankey = Sankey(scale=0.001)
sankey.add(flows=flows08, trunklength=10)
sankey.finish();
```

- A) It rounds every flow value to the nearest thousand athletes before drawing
- B) It scales the flow values down so the diagram is drawn at a reasonable size
- C) It sets the gap between layers to one thousandth of the length of the trunk
- D) It sets the outline of the diagram to a line width of a thousandth of a point

**343.** The three variables are positive athlete counts, and the goal is one inflow (New) and two outflows (Continuing, Completed), as in the notebook. What is wrong with this code?

```python
flows08 = [incoming08, out_continue08, outgoing08]

fig, ax = plt.subplots(figsize=(9,6))
sankey = Sankey(scale=0.001, ax=ax)
sankey.add(flows=flows08, trunklength=10,
           orientations=[0, 0, 1],
           labels=['New', 'Continuing', 'Completed'])
sankey.finish();
```

- A) All three flows are positive, so the two outflows are not marked as negative values
- B) scale=0.001 is too small, so the three flows are rounded down to zero and vanish
- C) orientations= needs a fourth entry, because the trunk itself counts as one flow
- D) ax=ax cannot be given to Sankey, which always has to create a figure of its own

**344.** flows08 holds one inflow followed by two outflows. Using the notebook's description of orientation values, which statements about this code are correct? Select all that apply.  *(select all that apply)*

```python
fig, ax = plt.subplots(figsize=(9,6))

sankey = Sankey(scale=0.001, ax=ax)
sankey.add(flows=flows08, trunklength=10,
           orientations=[0, 0, 1], pathlengths=[1, 1, 15],
           labels=['New', 'Continuing', 'Completed'])

sankey.finish();
```

- A) The diagram is drawn on the existing Axes ax
- B) The 'New' and 'Continuing' flows are horizontal (left or right)
- C) The 'Completed' flow points to the bottom
- D) Flows smaller than 0.001 are hidden by scale=0.001
- E) The 'Completed' flow points to the top

**345.** What do prior=0 and connect=(1, 1) do in the second .add() call?

```python
sankey = Sankey(ax=ax, scale=0.001)
sankey.add(flows=flows08, trunklength=10, orientations=[0, 0, 1],
           labels=['Start', 'Continue', 'Finish'])
sankey.add(flows=flows12, prior=0, connect=(1, 1), trunklength=10,
           orientations=[-1, 0, 0, 1],
           labels=['Start', '', 'Continue', 'Finish'])
sankey.finish();
```

- A) Attach this layer to layer 0, joining that layer's flow at index 1 to this layer's flow at index 1
- B) Draw this layer before layer 0, and then join its first flow to the second one of its own flows
- C) Give this layer priority 0 in the drawing order, with exactly one inflow and exactly one outflow
- D) Attach this layer to layer 1, joining that layer's flow at index 0 to this layer's flow at index 1

**346.** This call adds the 2016 layer after the 2008 layer (index 0) and the 2012 layer (index 1). Which two flows does it join?

```python
# flows12 = [new, continuing_in, -continuing_out, -finished]
# flows16 = [new, continuing_in, -all_out]
sankey.add(flows=flows16, prior=1, connect=(2, 1), trunklength=10,
           orientations=[-1, 0, 0], pathlengths=[5, 1, 5],
           labels=['Start', '', 'Finish'])
```

- A) The second flow of the 2008 layer (continuing out) and the second flow of the 2016 layer (continuing in)
- B) The third flow of the 2012 layer (continuing out) and the second flow of the 2016 layer (continuing in)
- C) The second flow of the 2012 layer (continuing in) and the third flow of the 2016 layer (all athletes out)
- D) The first flow of the 2016 layer (new athletes) and the first flow of the 2012 layer (new athletes)

**347.** In the notebook, before connecting the 2012 layer to the 2008 layer, the author checks that the numbers "line up". What must be true of the two flows named in connect=?

- A) They are the largest flows in their own layers, so that the two trunks are drawn at the same width
- B) They have the same sign, so that both of them are counted as inflows of the layer that is being added
- C) They sit at the same index in both of the lists, so connect= always has to repeat a single number
- D) They have equal magnitude: an outflow of -3581 on the prior layer meets an inflow of +3581 on this one

**348.** Which call does the notebook use after the last .add() to complete a Matplotlib Sankey diagram?

```python
sankey = Sankey(ax=ax, scale=0.001)
sankey.add(flows=flows08, trunklength=10, orientations=[0, 0, 1])
sankey.add(flows=flows12, prior=0, connect=(1, 1), trunklength=10,
           orientations=[-1, 0, 0, 1])
# final call
```

- A) sankey.draw(ax)
- B) sankey.connect()
- C) sankey.finish()
- D) sankey.show()

**349.** The notebook's finished three-layer Sankey diagram of the 2008, 2012 and 2016 Olympics leaves something out. What is it?

- A) Athletes who competed in all three of the Olympic Games
- B) Athletes who competed in 2012 and did not return in 2016
- C) Athletes who competed for the first time in 2016
- D) Athletes who competed in 2008 and 2016 but skipped 2012

**350.** What does this notebook code draw before the Sankey diagram is built?

```python
import matplotlib_venn as venn

athletes2008 = set(df[df.Year == 2008].ID)
athletes2012 = set(df[df.Year == 2012].ID)
athletes2016 = set(df[df.Year == 2016].ID)

fig, ax = plt.subplots(figsize=(9,6))
venn.venn3(subsets=[athletes2008, athletes2012, athletes2016],
           set_labels=['2008', '2012', '2016'], ax=ax)
```

- A) A bar chart with three bars giving the number of athletes at each of the Olympics
- B) A three-circle Venn diagram of how many athletes the 2008, 2012 and 2016 Olympics share
- C) A three-layer Sankey diagram of athletes flowing from the 2008 to the 2016 Olympics
- D) A chord diagram with three arcs, one for each of the Olympics, joined by chords

**351.** Which statements compare the SankeyFlow library with Matplotlib's Sankey class as the lecture and notebook do? Select all that apply.  *(select all that apply)*

- A) The notebook calls the Matplotlib approach a cumbersome, manual process
- B) SankeyFlow cannot draw onto a Matplotlib Axes
- C) SankeyFlow is restricted to left-to-right flows
- D) Matplotlib's Sankey takes (source, target, value) tuples
- E) SankeyFlow has a simpler API than Matplotlib
- F) SankeyFlow can often work out the list of nodes from the flows

**352.** What does flows contain when it is passed to sankeyflow.Sankey?

```python
df = pd.read_csv('canadian-energy.csv')
flows = list(df[['Source', 'Target', 'Value']].dropna()
             .reset_index(drop=True)
             .itertuples(index=False, name=None))
s = sankeyflow.Sankey(flows=flows)
```

- A) A list of (source, target, value) tuples, one for each flow
- B) A dictionary that maps each node name to its total inflow
- C) A list of signed numbers, positive for inflow and negative for outflow
- D) A square matrix with one row and one column for each node

**353.** Which line completes the notebook code so that the SankeyFlow diagram is rendered on ax?

```python
s = sankeyflow.Sankey(flows=flows)

fig, ax = plt.subplots(figsize=(16, 9))
# missing line
```

- A) ax.plot(s)
- B) s.finish()
- C) s.draw(ax)
- D) s.add(ax=ax)

**354.** How does the lecture describe a chord diagram in terms of charts covered earlier?

- A) Like a Sankey diagram embedded inside a donut chart, showing the flow between the donut's items
- B) Like a pie chart embedded inside a treemap, showing the shares held inside each rectangle
- C) Like a radar chart laid over a donut chart, showing a single value for each of the items
- D) Like a sunburst chart with its inner rings removed, showing the hierarchy between items

**355.** Which statements about the data behind the notebook's chord diagram are correct? Select all that apply.  *(select all that apply)*

- A) Each chord is one (source, target, value) tuple in a list
- B) Each item of the donut has its own row in the matrix
- C) The slides call this table an adjacency matrix
- D) Flows are signed, with negative numbers for outflow
- E) The chords are defined by a matrix of fluxes, which works like a lookup table

**356.** Why is index_col='origin' used when the migration data is loaded?

```python
df = pd.read_csv('migration.csv', index_col='origin')

fig, ax = plt.subplots(figsize=(9,6))
chord_diagram(df, ax=ax, names=df.columns);
```

- A) So pandas discards the origin column, which the chord diagram is unable to use
- B) So the rows are sorted into alphabetical order by the name of each origin region
- C) So each of the origin regions is read into its own DataFrame, one for each chord
- D) So the region names become the index, leaving only the numeric flux table in the columns

**357.** The DataFrame's column headers are the world regions. Which argument, as used in the notebook, fills the blank so that each arc of the chord diagram is labelled with its region?

```python
df = pd.read_csv('migration.csv', index_col='origin')

fig, ax = plt.subplots(figsize=(9,6))
chord_diagram(df, ax=ax, ______ );
```

- A) labels=df.index.name
- B) hue=df.columns
- C) names=df.columns
- D) set_labels=df.values

**358.** The notebook draws the migration chord diagram both ways (on separate Axes). Which statements are correct? Select all that apply.  *(select all that apply)*

```python
chord_diagram(df, ax=ax, names=df.columns)                 # version 1
chord_diagram(df, ax=ax, names=df.columns, directed=True)  # version 2
```

- A) In version 2 the chords are separated so that each one is in one direction only
- B) In version 2 the chords from a region to itself are removed from the diagram
- C) In version 1 no chords are drawn, because directed= has not been set
- D) In version 1 the chords are bidirectional: each represents the flow to and from a pair of regions

**359.** Which statements about the arguments of chord_diagram() match the notebook? Select all that apply.  *(select all that apply)*

```python
fig, ax = plt.subplots(figsize=(9,6))

chord_diagram(df, ax=ax, names=df.columns, pad=10,
              use_gradient=True, cmap='tab10', width=0.05);
```

- A) chord_colors= can give a list of specific colours for the chords
- B) pad= sets the separation between items
- C) ax= plots the diagram onto an existing Matplotlib Axes
- D) names= sets the title shown above the diagram
- E) cmap= specifies a colour map for the items and chords
- F) pad= sets the thickness of each chord

**360.** In the notebook's chord diagram of migration between world regions from 2005 to 2010, some chords start and end on the same region's arc. What do they represent?

- A) Migrants who went back to their region of origin within the five years
- B) Migration within that region, such as movement between Asian countries
- C) Flows that were too small to be drawn between two different regions
- D) Rounding error that is left over once the other chords have been drawn

**361.** A chord diagram shows switching between phone brands. Each brand has an arc on the circle. The chord between Nokia and Samsung is wide at the Nokia end and narrow at the other: 12% of respondents switched from Nokia to Samsung, but only 2% switched from Samsung to Nokia. Which statements about this diagram are correct? Select all that apply.  *(select all that apply)*

- A) A tapered chord means more respondents switched in one direction than in the other
- B) The chords are directed
- C) Chord colour encodes the year in which the switch took place
- D) Every brand's arc has the same length, whatever its share of respondents
- E) Chord thickness encodes the percentage of respondents who switched between two brands

**362.** You have a table of migration between eight world regions, where people can move from any region to any other and also within a region, and you want to show the flow between every pair in one figure. Based on Lecture 10, which chart is the natural choice?

- A) A chord diagram, with regions around a circle and chords for the flows between them
- B) A Venn diagram, with one circle for each region and overlaps for the flows
- C) A sunburst chart, with regions as the rings and flows as the widths of the rings
- D) A treemap, with one rectangle for each region sized by its total emigration

**363.** An analyst wants to show how Canada's energy moves from each source through to exports and to the sectors that consume it, with the quantity visible at every step. Which chart type from the lecture is designed for this?

- A) A radar chart, with one axis for each sector and the radius for the quantity
- B) A waffle chart, with one square standing for each unit of energy produced
- C) A Sankey diagram, with nodes for each stage and link thickness for the quantity
- D) A dendrogram, with branches for each stage and branch height for the quantity

**364.** Which statements about the arguments in this notebook code are correct? Select all that apply.  *(select all that apply)*

```python
sankey = Sankey(scale=0.001, ax=ax)
sankey.add(flows=flows08, trunklength=10,
           orientations=[0, 0, 1],
           labels=['New', 'Continuing', 'Completed'])
sankey.add(flows=flows12, prior=0, connect=(1, 1), trunklength=10,
           orientations=[-1, 0, 0, 1],
           labels=['Start', '', 'Continue', 'Finish'])
sankey.finish();
```

- A) prior=0 refers to the first layer that was added
- B) labels= gives the text label for each flow in the layer
- C) orientations= has one entry for each flow in the layer
- D) connect=(1, 1) joins the layers named 'New' and 'Start'
- E) labels= sets the colour used to draw each flow
- F) flows= is a list of inflow and outflow sizes for one layer

**365.** Each variable on the right-hand side is a Python set of athlete IDs for one Olympics. Which statements about flows12 are correct? Select all that apply.  *(select all that apply)*

```python
incoming12 = len(athletes2012.difference(athletes2008))
in_continue12 = len(athletes2012.intersection(athletes2008))
out_continue12 = len(athletes2012.intersection(athletes2016))
outgoing12 = len(athletes2012.difference(athletes2016))

flows12 = [incoming12, in_continue12,
           -1 * out_continue12, -1 * outgoing12]
```

- A) incoming12 counts athletes in 2012 who did not compete in 2008
- B) outgoing12 counts athletes who competed in both 2012 and 2016
- C) incoming12 counts every athlete who competed in 2012
- D) The layer has two inflows followed by two outflows
- E) in_continue12 counts athletes who competed in both 2008 and 2012

**366.** Lecture 10 uses three tools for flow plots. Which pairings of a tool with the input it takes are correct? Select all that apply.  *(select all that apply)*

- A) SankeyFlow: a list of (source, target, value) tuples
- B) SankeyFlow: a square adjacency matrix with a zero diagonal
- C) chord_diagram(): a list of signed inflows and outflows per layer
- D) Matplotlib's Sankey class: a list of signed flow values for each layer
- E) mpl_chord_diagram's chord_diagram(): a square matrix of fluxes between items


## L11 Radar and polar plots

**367.** Lecture 11 contrasts Cartesian designs with radial designs. Which of the following does the lecture give as examples of radial designs? Select all that apply.  *(select all that apply)*

- A) Bar plot
- B) Pie chart
- C) Scatter plot
- D) Line plot
- E) Sunburst chart
- F) Chord diagram

**368.** The lecture converts a point from Cartesian coordinates (x, y) to polar coordinates (r, theta). Which pair of formulas does it give?

- A) r is the square root of x times y; theta is the inverse cosine of y over x
- B) r is the square root of x squared plus y squared; theta is the inverse tangent of y over x
- C) r is x plus y; theta is the inverse tangent of x over y, measured in degrees
- D) r is x squared plus y squared; theta is the product of x and y, in radians

**369.** According to the lecture, how is a bar chart with n categories turned into a radar plot?

- A) Each category becomes an arc on the edge of a circle, and chords are drawn between the arcs with widths set by the values
- B) Each category becomes a ring around the centre, and the thickness of the ring is made proportional to the value of that category
- C) Each category becomes a slice of a circle, and the angle taken up by the slice is made proportional to the value of that category
- D) Each category becomes a spoke at an evenly spaced angle, its value becomes the distance from the centre, and the points are joined

**370.** Using the lecture's rule that category i of n sits at angle (i / n) x 360 degrees, a radar plot has 8 categories indexed 0 to 7. At what angle is the spoke for the category with index 2?

- A) 72 degrees
- B) 45 degrees
- C) 90 degrees
- D) 180 degrees

**371.** A radar chart has 12 spokes, one for each pillar of a competitiveness index (Institutions, Infrastructure, Health and primary education, Market size, Innovation and so on), with rings marking scores from 1 to 7. A blue outline shows Canada and a grey filled shape shows the average for Europe and North America. Which statements about reading this chart are correct? Select all that apply.  *(select all that apply)*

- A) Where the blue outline lies outside the grey shape, Canada scores above the regional average
- B) The angle between two neighbouring spokes encodes how strongly those pillars are correlated
- C) A point further from the centre on a spoke means a higher score on that pillar
- D) The length of the blue outline between two spokes gives Canada's score for that pair
- E) Each spoke represents one pillar of the index

**372.** The notebook starts from a line plot of the number of videos a channel publishes on each day of the week and converts it to a radar plot. What reason does it give for choosing a radar plot?

- A) The day of week is categorical, so a line plot of it is never allowed
- B) The day of week is periodic, so the last value leads back to the first
- C) The counts are proportions of a whole, so they have to fill a circle
- D) The counts vary over a wide range, so a radial axis compresses them

**373.** A radar chart titled "Learning Around the Clock" has 24 spokes for the hours of the day and two outlines, one per semester, for the share of learning-platform activity in each hour. Both outlines bulge out near 12 PM and near 9 PM, giving what the caption calls a butterfly-like pattern. The lecture then shows the same data as an ordinary line chart with hour on the x axis. What does the radial version make visible that the Cartesian one breaks?

- A) The cycle is continuous: 11 PM sits next to midnight instead of at the opposite end of the axis
- B) The exact values are easier to read, because radial distances are more precise than heights
- C) The total activity in each semester, which is given by the number of spokes that are drawn
- D) The two semesters can be compared, which is not possible when two lines share a Cartesian axis

**374.** In the lecture's terms, what is a polar plot (also called a circular bar plot)?

- A) A line chart drawn in polar coordinates: the points on the spokes are joined in a polygon
- B) A scatter plot drawn in polar coordinates: each category is a dot whose size is the value
- C) A pie chart with a hole in the centre: each category is a slice whose angle is the value
- D) A bar chart drawn in polar coordinates: each category is a wedge whose radius is the value

**375.** The lecture notes that in a polar plot drawn from the centre, the area of a wedge is proportional to the square of its value. Two categories have values 10 and 20 and wedges of the same angular width. How do their areas compare?

- A) The second wedge has eight times the area of the first
- B) The two wedges have equal areas but different radii
- C) The second wedge has four times the area of the first
- D) The second wedge has two times the area of the first

**376.** The lecture gives the wedge area for a polar plot with an inner hole of radius y0 as proportional to (y + y0) squared minus y0 squared, which equals y times (y + 2 y0). Two wedges have values 1 and 2. With no hole their areas are in the ratio 1 to 4. What is the ratio when y0 = 1?

- A) 1 to 4
- B) 3 to 8
- C) 1 to 2
- D) 4 to 9

**377.** A circular bar chart titled "Seattle collisions by hour" has 24 wedges arranged like a clock face, one for each hour, with longer wedges between midday and the evening commute. What does the length of a wedge represent?

- A) The share of the day that has passed by that hour
- B) The average speed of the vehicles involved in that hour
- C) The number of hours since the previous collision
- D) The number of collisions recorded in that hour of the day

**378.** What does the lecture say about drawing radar and polar plots with Matplotlib and Seaborn?

- A) Neither has an intrinsic radar or polar plotting function; you set the Axes coordinate system to polar instead
- B) Seaborn has a dedicated radar function, while Matplotlib needs the polar coordinate system to be set by hand
- C) Both have dedicated radar and polar functions, but those functions only work on rectilinear Axes objects
- D) Neither can draw in polar coordinates at all, so a separate library has to be installed for radial designs

**379.** Which argument fills the blank so that ax uses polar coordinates, as in the lecture notebook?

```python
fig, ax = plt.subplots(figsize=(6,4), ______ )

sns.lineplot(x='angle', y='count', data=df_nba, ax=ax)
```

- A) subplot_kw=dict(projection='polar')
- B) layout='polar'
- C) sharex='polar', sharey='polar'
- D) gridspec_kw=dict(coords='polar')

**380.** No projection is specified here. According to the lecture, which coordinate system does ax use?

```python
fig, ax = plt.subplots()
```

- A) None, until the first plotting call selects one
- B) Rectilinear (Cartesian), which is the default
- C) Polar, which is the default for a single Axes
- D) Radial, which is the default for Seaborn calls

**381.** What is the purpose of the second line?

```python
df['publish_dayofweek'] = df.publish_time.dt.dayofweek   # 0 to 6
# ...
df_nba['angle'] = df_nba['publish_dayofweek'] / 7 * 2 * 3.14159
```

- A) It converts each day number into an angle in degrees, so that the 7 days cover from 0 up to 360
- B) It converts each day number into a fraction of the week, which Matplotlib then reads as a percentage
- C) It converts each day number into an angle in radians, spreading the 7 days evenly around the circle
- D) It converts the count for each day into a radius, so that the largest count just reaches the edge

**382.** A student writes this instead of the notebook's version, and the points end up at the wrong places around the circle. What is the mistake?

```python
df_nba['angle'] = df_nba['publish_dayofweek'] / 7 * 360

fig, ax = plt.subplots(subplot_kw=dict(projection='polar'))
sns.lineplot(x='angle', y='count', data=df_nba, ax=ax)
```

- A) sns.lineplot cannot draw on polar Axes, so Matplotlib's own ax.plot has to be used instead
- B) subplot_kw must be given as a dict literal with braces and not by calling dict() with keywords
- C) The division should be by 6 and not by 7, because the day numbers only run from 0 up to 6
- D) The angles are in degrees, but Matplotlib's polar Axes expect them in radians (0 to 2 pi)

**383.** What values does the new column hold?

```python
df = pd.read_csv('CA_videos.csv', parse_dates=['trending_date', 'publish_time'])
df['publish_dayofweek'] = df.publish_time.dt.dayofweek
```

- A) Day names as text, such as 'Monday' and 'Tuesday'
- B) Integers from 0 to 6, where 0 is Monday and 6 is Sunday
- C) Day of the month as an integer, from 1 up to 31
- D) Integers from 1 to 7, where 1 is Sunday and 7 is Saturday

**384.** Which statements about this notebook code are correct? Select all that apply.  *(select all that apply)*

```python
fig, ax = plt.subplots(subplot_kw=dict(projection='polar'))
sns.lineplot(x='angle', y='count', data=df_nba, ax=ax)

ax.set_xticks([x / 7 * 2.0 * 3.14159 for x in range(7)])
ax.set_xticklabels(['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun'])
ax.set_xlabel('')
ax.set_ylabel('')
ax.set_ylim((0, 25))
```

- A) set_ylim sets the range of angles shown, from 0 to 25 degrees
- B) set_xticklabels replaces the angle labels with the names of the days
- C) set_ylim sets the range of the radial axis, from 0 at the centre to 25
- D) set_xticks sets the positions of the rings along the radius
- E) set_xticks places seven ticks at evenly spaced angles around the circle

**385.** In the notebook's first radar chart of videos per weekday, the line stops at Sunday and does not connect back to Monday. What explanation does the notebook give?

- A) The connection is not in the data: the first point must be repeated at the end to close the loop
- B) The angles were given in radians, and the loop only closes when they are given in degrees
- C) Seaborn's lineplot cannot draw closed shapes, so Matplotlib's fill function has to be used
- D) The radial axis limit is too small, so the final segment of the line is clipped at the edge

**386.** What do these two lines do to df_nba before the radar chart is redrawn?

```python
# df_nba has rows 0 to 6 (Monday to Sunday)
df_nba.loc[7, :] = df_nba.loc[0]
df_nba.loc[7, 'angle'] = 2.0 * 3.14159
```

- A) Add an eighth day to the week, then spread all eight rows evenly so each takes one eighth of a turn
- B) Overwrite Sunday's row with Monday's values, then set its angle to 2 pi so that Sunday is not drawn
- C) Move Monday's row to the end of the table, then double its count so the outline reaches the edge
- D) Add an eighth row that copies Monday's row, then set its angle to 2 pi so the line returns to the start

**387.** In the notebook's radar chart, Monday is placed at angle 0 and each later day at a larger angle. With Matplotlib's default polar Axes as shown in the lecture, where does Monday appear and in which direction do the days progress?

- A) Monday is at the top, and the days progress clockwise like a clock face
- B) Monday is at the top, and the days progress counter-clockwise
- C) Monday is at the right-hand side, and the days progress counter-clockwise
- D) Monday is at the right-hand side, and the days progress clockwise

**388.** The notebook reports that this does not give a good circular bar plot. Which replacement for line A does the notebook use to fix it?

```python
fig, ax = plt.subplots(subplot_kw=dict(projection='polar'))

sns.barplot(x='angle', y='count', data=df_nba, ax=ax)   # line A

ax.set_xticks([x / 7 * 2.0 * 3.14159 for x in range(7)])
ax.set_xticklabels(['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun'])
```

- A) ax.pie(df_nba['count'], labels=df_nba['angle'])
- B) ax.bar(df_nba['angle'], df_nba['count'])
- C) sns.lineplot(x='angle', y='count', data=df_nba, ax=ax)
- D) sns.barplot(x='count', y='angle', data=df_nba, ax=ax)

**389.** Call 2 is commented out here; either call can be used on these polar Axes. What kind of chart does each call give, in the notebook's terms?

```python
fig, ax = plt.subplots(subplot_kw=dict(projection='polar'))

sns.lineplot(x='angle', y='count', data=df_nba, ax=ax)     # call 1
# ax.bar(df_nba['angle'], df_nba['count'])                # call 2
```

- A) Call 1 gives a radar chart; call 2 gives a polar chart (circular bar plot)
- B) Call 1 gives a polar chart (circular bar plot); call 2 gives a radar chart
- C) Call 1 gives a chord diagram; call 2 gives a polar chart with a hole
- D) Call 1 gives a radar chart; call 2 gives a pie chart with equal slices

**390.** Which statements summarise what the notebook says about working with polar coordinates in Matplotlib? Select all that apply.  *(select all that apply)*

- A) There is not robust documentation for polar plotting, and it is very much a manual process
- B) Polar Axes close a line plot back onto its first point automatically
- C) Every Seaborn plotting function works on polar Axes without any change to the data
- D) A number of functions will not work as usual, so fine tuning a radial design may take more work
- E) Many Matplotlib functions work as usual, but data points specify angle and radius, not x/y position

**391.** A student has average hourly electricity use for the 24 hours of a day and wants a figure that shows the daily cycle as a closed shape, with the value for each hour as a distance from the centre and neighbouring hours joined by a line. Which chart from Lecture 11 is this, and how would it be built in Matplotlib?

- A) A chord diagram: a matrix of flows between the hours passed to chord_diagram()
- B) A polar plot: a Seaborn bar plot on rectilinear Axes, with the bars sorted by size
- C) A radar plot: a line plot on polar Axes, with the first point repeated at the end
- D) A pie chart: one slice for each hour, with the angle of the slice set to the value

**392.** After this notebook step, what does one row of df hold?

```python
df = (df[['video_id', 'publish_dayofweek', 'channel_title']]
      .drop_duplicates()
      .groupby(['channel_title', 'publish_dayofweek'])
      .count()
      .reset_index()
      .rename(columns={'video_id': 'count'}))
```

- A) One channel, and the total number of videos it published across all seven days of the week
- B) One video, the day of the week on which it was published, and the number of times that it trended
- C) One day of the week, and the number of channels that published at least one video on that day
- D) One channel, one day of the week, and the number of distinct videos that channel published on that day

**393.** A student expects a radar chart but gets an ordinary line chart with the days along a horizontal axis. Which change gives the radar chart, following the notebook?

```python
df_nba['angle'] = df_nba['publish_dayofweek'] / 7 * 2 * 3.14159

fig, ax = plt.subplots(figsize=(6,4))
sns.lineplot(x='angle', y='count', data=df_nba, ax=ax)
ax.set_xticks(df_nba.angle.unique())
ax.set_xticklabels(['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun'])
```

- A) Remove the set_xticks call, because ticks force a rectilinear layout
- B) Replace sns.lineplot with sns.barplot, which switches the Axes to polar
- C) Multiply the angle column by 360 so that it is expressed in degrees
- D) Create the Axes with subplot_kw=dict(projection='polar') in plt.subplots

**394.** Which statements describe how the data is interpreted on these polar Axes, according to the notebook? Select all that apply.  *(select all that apply)*

```python
fig, ax = plt.subplots(subplot_kw=dict(projection='polar'))

sns.lineplot(x='angle', y='count', data=df_nba, ax=ax)
```

- A) A full turn of 360 degrees corresponds to 2 pi, about 6.28
- B) The x data is treated as the angle, called theta
- C) The y data is treated as the vertical position in the figure
- D) Angles are specified in degrees from 0 to 360
- E) Angles are specified in radians
- F) The y data is treated as the radius

**395.** A radial bar chart is drawn around an empty circle, so every bar starts at an inner radius y0 and not at the centre. Using the lecture's formulas for wedge area, which statements are correct? Select all that apply.  *(select all that apply)*

- A) With no hole, the area of a wedge is proportional to y squared
- B) With a hole, the area can be written as y times (y + 2 y0)
- C) With a hole, the area depends only on y0 and not on the value y
- D) With a hole, the area is proportional to (y + y0) squared minus y0 squared
- E) With a hole, the area is proportional to y cubed

**396.** The lecture shows Florence Nightingale's "Diagram of the Causes of Mortality in the Army in the East". Which statements about this diagram are correct? Select all that apply.  *(select all that apply)*

- A) The angle of each wedge is proportional to the number of deaths
- B) The points for each month are joined into one closed outline
- C) It is a polar plot (a polar area or coxcomb diagram)
- D) The coloured wedges for the different causes of death are each measured from the centre
- E) Each wedge stands for one month

**397.** df_nba and df_sportsnet each hold one channel's weekly counts with an 'angle' column. Which statements about this notebook code are correct? Select all that apply.  *(select all that apply)*

```python
df2 = pd.concat([df_nba, df_sportsnet]).reset_index(drop=True)

fig, ax = plt.subplots(subplot_kw=dict(projection='polar'))
ax = sns.lineplot(x='angle', y='count', data=df2,
                  hue='channel_title', ax=ax)
```

- A) pd.concat stacks the two tables into one DataFrame
- B) Both lines are drawn on the same polar Axes
- C) Two radar charts are drawn side by side, one for each channel
- D) A single line shows the sum of the two channels' counts
- E) hue='channel_title' draws a separately coloured line for each channel

**398.** The notebook tries each of these calls (in separate cells) on polar Axes. Which statements match what the notebook reports? Select all that apply.  *(select all that apply)*

```python
fig, ax = plt.subplots(subplot_kw=dict(projection='polar'))

sns.lineplot(x='angle', y='count', data=df_nba, ax=ax)   # call 1
sns.barplot(x='angle', y='count', data=df_nba, ax=ax)    # call 2
ax.bar(df_nba['angle'], df_nba['count'])                 # call 3
```

- A) Call 1 works: line plots are one of the Seaborn functions that work with polar coordinates
- B) Call 3 fails, because Matplotlib bars can only be drawn on rectilinear Axes
- C) Call 2 does not work well: Seaborn's bar plot function struggles with polar coordinates
- D) Call 1 fails, because no Seaborn function can draw on polar Axes
- E) Call 3 works well: the built-in Matplotlib bar plot handles polar coordinates

**399.** Which statements correctly compare radar plots and polar plots as Lecture 11 presents them? Select all that apply.  *(select all that apply)*

- A) Both place each category at its own angle around a centre
- B) A radar plot joins the points on neighbouring spokes with a line
- C) A radar plot can only show one item, never two outlines together
- D) A polar plot encodes each value in the angle taken up by its wedge
- E) A polar plot draws a separate wedge or bar for each category
- F) Both show a category's value as a distance from the centre


## L12 Rug, strip, swarm, boxen plots

**400.** How does a rug plot show a distribution of values?

- A) It draws a smooth curve that estimates the density of the values
- B) It draws a box for the quartiles, with whiskers out to the extremes
- C) It draws a small tick for each data point along a quantitative axis
- D) It draws a bar for each bin, with the bar height giving the count

**401.** Which statements about rug plots match the lecture and notebook? Select all that apply.  *(select all that apply)*

- A) They replace the need for any other distribution plot
- B) They are usually found along the bottom of a figure, paired with another distribution plot
- C) Each tick marks the location of an individual data value
- D) Taller ticks mark values that occur more often in the data
- E) The height of the tick marks has no meaning
- F) They are also called barcode plots

**402.** What does this notebook code draw?

```python
df_cars = df[(df.year == 2013) & (df.brand.isin(['BMW', 'Hyundai']))]

fig, ax = plt.subplots()

sns.violinplot(x='price', data=df_cars, ax=ax)
sns.rugplot(x='price', data=df_cars, ax=ax)
```

- A) A violin plot of price, with every car drawn as a dot inside the violin
- B) A violin plot of price, with a tick along the price axis for each car
- C) A histogram of price, with a smoothed density curve drawn over the bars
- D) Two violin plots of price side by side, one for each of the two brands

**403.** Which rows of the used-cars DataFrame does df_cars contain?

```python
df_cars = df[(df.year == 2013) & (df.brand.isin(['BMW', 'Hyundai']))]
```

- A) Cars from the year 2013 whose brand is either BMW or Hyundai
- B) Cars from any year whose brand is both BMW and Hyundai at once
- C) Cars from every year except 2013 that are neither of the two brands
- D) Cars from the year 2013, together with all BMW and Hyundai cars

**404.** What does hue='brand' do in the rugplot() call?

```python
fig, ax = plt.subplots()

sns.violinplot(x='price', data=df_cars, hue='brand', ax=ax)
sns.rugplot(x='price', data=df_cars, hue='brand', ax=ax)
```

- A) It replaces the ticks by one average line for each brand
- B) It moves each brand's ticks onto a separate set of Axes
- C) It colours each tick by the brand of the car it stands for
- D) It makes ticks taller for the brand that has more cars

**405.** The lecture describes strip plots and swarm plots as "1D scatter plots". What does that mean?

- A) They show one point for each category, placed at the mean of the quantitative variable
- B) They show the values of the data points for a single quantitative variable, not for two
- C) They show two quantitative variables, but only one of them is given an axis with ticks
- D) They show the data after it has been reduced to a single dimension by a projection

**406.** In a strip plot of price along the x axis, the points are scattered a little above and below a baseline. Why?

- A) The vertical position encodes a second variable, in the same way as an ordinary scatter plot
- B) The vertical position encodes how many other points share exactly the same price value
- C) The points are sorted, so those higher up were recorded later than those lower down
- D) Random jitter is added to reduce overlap between points; the vertical position has no meaning

**407.** Which argument, as used in the notebook, adjusts how far the points are spread around the baseline?

```python
sns.stripplot(x='price', data=df_cars, ______ )
```

- A) jitter=0.05
- B) alpha=0.05
- C) spread=0.05
- D) bw_adjust=0.05

**408.** Which statements correctly compare strip plots and swarm plots, according to the lecture and notebook? Select all that apply.  *(select all that apply)*

- A) A swarm plot summarises the data into quartile boxes
- B) A swarm plot spaces the points so that they avoid overlapping each other
- C) Both draw one mark for each data point of a quantitative variable
- D) A swarm plot spaces the points more evenly above and below a baseline
- E) In both, the position of a point across the baseline has no meaning
- F) A strip plot guarantees that no two points ever overlap

**409.** Two plots of the same 200 car prices are shown. In plot A the dots form a horizontal band of random thickness, with many dots drawn on top of each other where prices are common. In plot B no dots overlap, and the dots pile up symmetrically above and below a centre line, so the pile is tallest where prices are common. Which plot is which?

- A) A is a strip plot and B is a swarm plot
- B) A is a rug plot and B is a strip plot
- C) A is a strip plot and B is a boxen plot
- D) A is a swarm plot and B is a strip plot

**410.** Which Seaborn function fills the blank to draw every car's price as a point, with the points arranged so that none overlap?

```python
sns.______(x='price', data=df_cars)
```

- A) boxenplot
- B) stripplot
- C) swarmplot
- D) rugplot

**411.** df_cars holds BMW and Hyundai cars. Which statements about this notebook call are correct? Select all that apply.  *(select all that apply)*

```python
sns.swarmplot(x='price', data=df_cars, y='brand',
              hue='transmission', palette='Set2')
```

- A) The colours are taken from the 'Set2' palette
- B) Price is shown on the horizontal axis
- C) There is a separate swarm of points for each brand
- D) The size of each point encodes the transmission type
- E) Each point is the average price of one brand
- F) The points are coloured by the car's transmission type

**412.** df_cars holds cars of two brands. Following the lecture's rule for multiple categories, what does this call draw?

```python
sns.stripplot(x='price', y='brand', data=df_cars)
```

- A) Two bars, one for each brand, whose lengths give the mean price
- B) Two strips of points, one for each brand, along a shared price axis
- C) One strip of points, with the two brands mixed together in the strip
- D) A scatter plot of two quantitative variables, price and brand rank

**413.** A graphic titled "The Spells of Harry Potter" has one row for each spell. Along each row a semi-transparent dot is placed at the position in the books where the spell is mentioned, and dots are coloured by book. Which chart type from Lecture 12 is this?

- A) A radar plot with one spoke for each of the categories
- B) A boxen plot with one stepped box for each category
- C) A violin plot with a rug plot drawn along the bottom
- D) A strip plot with multiple strips, one for each category

**414.** A graphic shows household income on a horizontal axis. The dots stand for Chicago households; they are stacked so that none overlap, forming a separate pile for each racial or ethnic group, and a vertical line marks each group's median. Which chart type from Lecture 12 is this, and what is its advantage here?

- A) A swarm plot: non-overlapping points show the shape of each group's distribution
- B) A boxen plot: the stepped boxes show each household as a separate point
- C) A strip plot: random jitter hides the shape of each group's distribution
- D) A rug plot: the height of each tick shows how many households it stands for

**415.** Which statements about boxen plots match the lecture and notebook? Select all that apply.  *(select all that apply)*

- A) They are a modification of box plots that adds boxes at further quantiles
- B) They show only the median and the two quartiles
- C) They are also called letter-value plots
- D) They convey more about the shape of the distribution, particularly in the tails
- E) They are also described as enhanced box plots
- F) They draw one point for every observation in the data

**416.** According to the notebook, for which kinds of distribution do boxen plots work well? Select all that apply.  *(select all that apply)*

- A) Distributions whose values are all exactly the same
- B) Distributions of a categorical variable with no order
- C) Distributions that have a large number of data points
- D) Distributions with a narrow inter-quartile range compared to their full range
- E) Distributions that have only a handful of data points

**417.** In the lecture's boxen plot, box i encompasses (1 - 2^(-i)) x 100% of the data, so box 1 is the ordinary box holding 50%. What share of the data lies inside box 3?

- A) 66.7%
- B) 75%
- C) 87.5%
- D) 93.75%

**418.** In the lecture's boxen plot, the limits of box i run from the 2^(-(i+1)) x 100 percentile to the (1 - 2^(-(i+1))) x 100 percentile. Between which percentiles does box 2 extend?

- A) The 6.25th and the 93.75th
- B) The 10th and the 90th
- C) The 25th and the 75th
- D) The 12.5th and the 87.5th

**419.** According to the notebook, what does k_depth='full' do in this call?

```python
fig, ax = plt.subplots()

sns.boxenplot(x='price', data=df, width_method='exponential',
              k_depth='full', ax=ax)
```

- A) Draws boxes except for the last 5 to 8 data points
- B) Draws all boxes, continuing out to the ends of the data
- C) Fills each box with a solid colour and no outline
- D) Draws the boxes across the full width of the Axes

**420.** The notebook lists four settings for the k_depth= argument of sns.boxenplot(). Which pairings of a setting with its meaning are correct? Select all that apply.  *(select all that apply)*

- A) 'proportion': draw up to 0.7% of the data
- B) 'trustworthy': draw boxes as long as the 95% CI of each quantile does not overlap the next
- C) 'tukey': make each box width proportional to its number of points
- D) 'tukey': draw boxes except for the last 5 to 8 data points
- E) 'full': draw only the central box and the median line

**421.** The notebook names two important arguments of sns.boxenplot(): one controls the number of boxes and the other controls the meaning of the width of the boxes. Which pairing is correct?

- A) hue= controls the number of boxes; k_depth= controls the box widths
- B) k_depth= controls the number of boxes; width_method= controls the box widths
- C) jitter= controls the number of boxes; palette= controls the box widths
- D) width_method= controls the number of boxes; k_depth= controls the box widths

**422.** The lecture shows 10,000 values from a heavy-tailed distribution drawn two ways. The box plot has a small box and a great many separate points marked beyond the whiskers. The letter-value (boxen) plot of the same data has a run of progressively smaller boxes extending far into each tail. What is the lecture's point?

- A) A box plot and a boxen plot always show the same information, and they differ only in the colours of the boxes
- B) A boxen plot should only be used for small samples, since it draws a separate box for each one of the observations
- C) With many data points a box plot labels a mass of tail values as outliers, while a boxen plot shows the tail's shape
- D) With many data points a box plot becomes more accurate, while a boxen plot hides the values in the tails of the data

**423.** Lecture 12 introduces four Seaborn functions. Which pairings of a function with what it draws are correct? Select all that apply.  *(select all that apply)*

- A) sns.stripplot(): a 1D scatter plot with jitter around a baseline
- B) sns.boxenplot(): a letter-value plot with boxes at further quantiles
- C) sns.swarmplot(): a smooth density curve of the data values
- D) sns.stripplot(): stepped boxes that each hold half the remaining data
- E) sns.rugplot(): small ticks along an axis, one for each data value

**424.** These four calls all follow the notebook. Which statements about them are correct? Select all that apply.  *(select all that apply)*

```python
sns.rugplot(x='price', data=df_cars, hue='brand', ax=ax)
sns.stripplot(x='price', data=df_cars, jitter=0.05)
sns.swarmplot(x='price', y='brand', data=df_cars, hue='transmission')
sns.boxenplot(x='price', data=df)
```

- A) The rugplot() call needs a y= variable to set tick heights
- B) All four use the same data= and x= style as other Seaborn plotting calls
- C) hue= can be used with rugplot() as well as with swarmplot()
- D) The boxenplot() call draws one point for each car
- E) jitter= adjusts the spread of points in the strip plot

**425.** You have 40,000 used-car prices. An ordinary box plot of them shows a thin box and thousands of points flagged as outliers in the upper tail. You want a single compact plot that shows how the tail is shaped without drawing every car. Which plot does Lecture 12 suggest?

- A) A swarm plot, which draws all 40,000 cars as points that do not overlap
- B) A rug plot on its own, which draws one tick for each of the 40,000 cars
- C) A strip plot with no jitter, which draws all of the cars along one line
- D) A boxen plot, which adds boxes at further quantiles into the tails

**426.** A violin plot of 150 car prices shows a smooth shape, but a reader asks where the individual cars actually fall along the price axis. You want to add that information without covering the violin. Which addition does the lecture show for this purpose?

- A) A rug plot along the bottom, with one small tick for each car's price
- B) A legend that lists each of the 150 prices beside the violin shape
- C) A boxen plot with k_depth='full', drawn over the top of the violin
- D) A second violin plot drawn over the first, in a contrasting colour

**427.** In the lecture's boxen plot, box i encompasses (1 - 2^(-i)) x 100% of the data and runs from the 2^(-(i+1)) x 100 percentile to the (1 - 2^(-(i+1))) x 100 percentile. Which statements follow? Select all that apply.  *(select all that apply)*

- A) Box 4 adds a further 6.25% of the data beyond box 3
- B) Box 2 encompasses 75% of the data
- C) Every box adds the same share of the data as the one before
- D) Box 1 holds the middle 50% of the data, like an ordinary box plot
- E) Box 2 runs from the 25th to the 75th percentile

**428.** df holds the prices of all cars in a large used-car data set, and the two calls are run in separate cells. Which statements match what the notebook shows and says? Select all that apply.  *(select all that apply)*

```python
sns.boxplot(x='price', data=df)     # plot 1
sns.boxenplot(x='price', data=df)   # plot 2
```

- A) Plot 1 has a thin, narrow box with many individual "outlier" points
- B) Plot 2 represents the data past the middle 50% with a series of stepped boxes
- C) Plot 2 draws one point for every car in the data set
- D) In plot 2, each subsequent box contains half of the remaining data
- E) Plot 2 shows a smooth density curve mirrored about the axis

**429.** The notebook lists three settings for width_method=. Which pairings of a setting with its meaning are correct? Select all that apply.  *(select all that apply)*

```python
sns.boxenplot(x='price', data=df, width_method=______, ax=ax)
```

- A) 'area': the number of boxes is proportional to the figure's area
- B) 'area': the width is proportional to the percentage of data covered
- C) 'linear': the width is reduced by a constant linear factor for each step
- D) 'exponential': the width of each box is proportional to the number of data points it contains
- E) 'linear': every box is drawn with exactly the same width

**430.** Which argument fills the blank so that the width of each box is proportional to the number of data points it contains, as described in the notebook?

```python
fig, ax = plt.subplots()

sns.boxenplot(x='price', data=df, ______, k_depth='full', ax=ax)
```

- A) width_method='area'
- B) width_method='tukey'
- C) width_method='exponential'
- D) width_method='linear'

**431.** Which of the plots covered in Lecture 12 and its notebook draw a separate mark for every individual data point? Select all that apply.  *(select all that apply)*

- A) Strip plot
- B) Violin plot
- C) Swarm plot
- D) Rug plot
- E) Boxen plot

**432.** A student wants the swarm points drawn on top of the violins, as in the notebook, but gets two separate figures. What is the cause?

```python
fig, ax = plt.subplots(figsize=(9, 6))
sns.violinplot(x='price', y='brand', data=df_cars, ax=ax)

fig, ax = plt.subplots(figsize=(9, 6))
sns.swarmplot(x='price', y='brand', data=df_cars,
              color='black', ax=ax)
```

- A) The swarmplot() call uses color='black', which Seaborn only accepts when the plot is alone on its Axes
- B) The second plt.subplots() call creates a new figure and Axes, so the swarm plot is not drawn on the violins
- C) The violinplot() call must come after the swarmplot() call, or else Seaborn opens a new figure for it
- D) The two calls use the same x= and y= columns, which forces Seaborn to separate them into two figures

**433.** The notebook says strip and swarm plots integrate well with box plots and violin plots. Which line fills the blank to add every car as a jittered point over the boxes?

```python
fig, ax = plt.subplots()

sns.boxplot(x='price', y='brand', data=df_cars, ax=ax)
______
```

- A) sns.stripplot(x='price', y='brand', data=df_cars, color='black', ax=ax)
- B) sns.boxenplot(x='price', y='brand', data=df_cars, color='black', ax=ax)
- C) sns.rugplot(x='brand', y='price', data=df_cars, color='black', ax=ax)
- D) sns.violinplot(x='price', y='brand', data=df_cars, color='black', ax=ax)


## L13 Kernel density estimation

**434.** According to Lecture 13, which statement correctly contrasts a probability mass function (PMF) with a probability density function (PDF)?

- A) A PMF describes a continuous variable and integrates to 1; a PDF describes a discrete variable and sums to 1.
- B) A PMF gives P(X = x) for a discrete variable and sums to 1; a PDF describes a continuous variable and integrates to 1.
- C) A PMF and a PDF are the same function; the name depends only on whether bars or a line are drawn.
- D) A PMF may be negative for unlikely outcomes; a PDF must lie between 0 and 1 at every point.

**435.** A discrete random variable X takes the values 2.3, 5.1, 6 and 9 with probabilities 1/4, 1/2, 1/8 and 1/8 (the PMF example in Lecture 13). Which statements are correct? Select all that apply.  *(select all that apply)*

- A) The most likely single value of X is 5.1.
- B) p(4) = 0, because 4 is not a possible value of X.
- C) P(X = 6) = 0, because a single point has no area.
- D) p(2.3) + p(5.1) + p(6) + p(9) = 1.
- E) P(X ≤ 6) = 1/8, the probability listed for the value 6.

**436.** X is a continuous random variable with probability density function p(x). According to Lecture 13, what is P(X = x) for one exact value x?

- A) 1, because the density integrates to 1 over the real line
- B) p(x), the height of the density curve at the value x
- C) p(x) divided by n, the number of samples in the data
- D) 0, because the integral from x to x encloses no area

**437.** A PDF is defined as p(x) = x²/3 for -1 ≤ x ≤ 2 and 0 elsewhere (the worked example in Lecture 13). What is P(0 ≤ X ≤ 1)?

- A) 1/3
- B) 7/9
- C) 8/9
- D) 1/9

**438.** Which of the following are properties of a probability density function p(x) of a continuous random variable, as defined in Lecture 13? Select all that apply.  *(select all that apply)*

- A) p(x) ≥ 0 for every x.
- B) The values of p at the observed data points must sum to 1.
- C) P(x1 ≤ X ≤ x2) is the area under p between x1 and x2.
- D) The integral of p(x) over the whole real line equals 1.
- E) p(x) can never be larger than 1 at any point.

**439.** A Lecture 13 slide plots four Gaussian densities with mean μ = 0 and standard deviations σ = 0.5, 1, 3 and 5 on the same axes. Which statements about the figure are correct? Select all that apply.  *(select all that apply)*

- A) The area under each of the four curves is 1.
- B) The σ = 0.5 curve is the tallest and the narrowest.
- C) All four curves are centred at x = 0.
- D) The σ = 5 curve is the tallest, since a larger σ means more probability.
- E) The wider curves enclose more area than the narrow ones.

**440.** On the 'types of distributions' slide in Lecture 13, one density curve has two separate peaks, one near x = -3 and one near x = 2.5. How does the lecture label this distribution?

- A) Mixture of Gaussians, which is bimodal
- B) Log-normal, which is skewed to the right
- C) Beta, which is U-shaped on the slide
- D) Weibull, which has one peak on the slide

**441.** Lecture 13 shows the pipeline: unknown density, then a sample, then 'bin and count' to get a histogram. If the bar heights are normalized so that they sum to 1, the lecture says the normalized histogram is the same as which object?

- A) A probability density function (PDF)
- B) A kernel density estimate (KDE)
- C) A probability mass function (PMF)
- D) A cumulative distribution function (CDF)

**442.** Lecture 13 writes the kernel density estimate as p(x) = (1/n) Σ K_h(x - x_i) and builds one from six data points, usually with the Gaussian kernel K_h(x - x_i) = N(x; x_i, h²). Which statements describe this construction? Select all that apply.  *(select all that apply)*

- A) Each data point gets its own bandwidth, taken from the count in its bin.
- B) The bandwidth h plays the role of the standard deviation of each kernel.
- C) The estimate at x adds up all the kernels evaluated at x and divides by n.
- D) One Gaussian kernel is centred on each data point x_i.
- E) One Gaussian kernel is centred on the midpoint of each histogram bin.

**443.** A Lecture 13 figure shows three KDEs of the same sample, each drawn over a dotted 'true density' that has two peaks. The left KDE is jagged with many narrow spikes, the middle one follows the dotted curve closely, and the right one is a single low, wide hump. Which statements are correct? Select all that apply.  *(select all that apply)*

- A) The left panel is the most accurate, since it shows the most detail.
- B) A larger bandwidth gives a smoother estimate.
- C) In the right panel the bandwidth is so large that the two peaks are hidden.
- D) The three panels are drawn from samples of different sizes.
- E) The bandwidth increases from the left panel to the right panel.

**444.** You draw a KDE of exam scores with sns.kdeplot() and get one broad, featureless hump, but a histogram of the same data clearly shows two groups of students. Which change is most likely to reveal the two groups in the KDE?

- A) Raise bw_adjust above 1 to smooth the curve further
- B) Add fill=True to shade the area under the curve
- C) Lower the smoothing bandwidth, e.g. set bw_adjust below 1
- D) Add clip= to truncate the two tails of the curve

**445.** The Lecture 13 notebook draws the same price histogram with the default bins, with 6 bins and with 250 bins. Which statements match what the notebook says about histograms? Select all that apply.  *(select all that apply)*

```python
sns.histplot(x='price', data=df)
sns.histplot(x='price', data=df, bins=6)
sns.histplot(x='price', data=df, bins=250)
```

- A) A histogram is a simple way to estimate the probability density of a variable.
- B) The bin width and the number of bins shape our view of the distribution.
- C) Too few bins give only a coarse view that may miss features.
- D) The number of bins has no visible effect on the shape of the histogram.
- E) Too many bins smooth the distribution into a single broad hump.

**446.** How do the two histograms produced by these calls differ, according to the Lecture 13 notebook?

```python
sns.histplot(x='price', data=df, stat='density')
sns.histplot(x='price', data=df, stat='probability')
```

- A) 'density' makes the total bar area equal 1; 'probability' makes the bar heights sum to 1.
- B) 'density' makes the bar heights sum to 1; 'probability' makes the total bar area equal 1.
- C) 'density' shows the raw count per bin; 'probability' shows the cumulative count.
- D) 'density' overlays a KDE curve on the bars; 'probability' removes that curve again.

**447.** According to the Lecture 13 notebook, which of these Seaborn calls involve a kernel density estimate? Select all that apply.  *(select all that apply)*

- A) sns.histplot(x='price', data=df, kde=True)
- B) sns.violinplot(x='price', data=df)
- C) sns.kdeplot(x='price', data=df)
- D) sns.scatterplot(x='price', y='mileage', data=df)
- E) sns.histplot(x='price', data=df, bins=250)

**448.** You have the call below and want a smoothed density curve drawn over the bars in the same call. Which argument does the Lecture 13 notebook add?

```python
sns.histplot(x='price', data=df)
```

- A) stat='density'
- B) kde=True
- C) fill=True
- D) bins='kde'

**449.** Which kernel function does Seaborn use for its KDE, and what computes it under the hood, according to the Lecture 13 notebook?

- A) A uniform (box) kernel, computed with numpy.histogram()
- B) A Gaussian kernel, computed with scipy.stats.gaussian_kde()
- C) A triangular kernel, computed with pandas rolling windows
- D) A Gaussian kernel, computed with scipy.cluster.hierarchy.linkage()

**450.** The Lecture 13 notebook draws the price KDE with these two settings. How does the second curve differ from the first?

```python
sns.kdeplot(x='price', data=df, bw_method='scott')
sns.kdeplot(x='price', data=df, bw_method=0.05)
```

- A) It is identical, because bw_method only has an effect on two-dimensional density plots.
- B) It is much smoother, because a numeric bandwidth always smooths more than Scott's method.
- C) It is much more jagged, because the small bandwidth lets individual data points show through.
- D) It is cut off at 5% of the price range, because the number 0.05 sets the clip limits.

**451.** In this call from the Lecture 13 notebook, bw_method is left at its default (Scott's method). What does bw_adjust=3 do?

```python
sns.kdeplot(x='price', data=df, bw_adjust=3, fill=True)
```

- A) It draws three density curves, each one smoother than the one before.
- B) It sets the bandwidth to exactly 3 price units and ignores bw_method.
- C) It divides the bandwidth chosen by bw_method by 3, so the curve has more detail.
- D) It multiplies the bandwidth chosen by bw_method by 3, so the curve is smoother.

**452.** Which statements about the bandwidth arguments used in the Lecture 13 notebook are correct? Select all that apply.  *(select all that apply)*

```python
sns.kdeplot(x='price', data=df, bw_method='scott')
sns.kdeplot(x='price', data=df, bw_method=0.05)
sns.kdeplot(x='price', data=df, bw_adjust=0.1, fill=True)
sns.violinplot(x='price', data=df, bw_adjust=0.5)
sns.violinplot(x='price', data=df, bw_method=1)
```

- A) bw_adjust is a multiplicative factor on the bandwidth and is 1 by default.
- B) bw_adjust only has an effect when bw_method is given as a number.
- C) bw_method can also be a number that sets a specific bandwidth value.
- D) sns.violinplot() accepts neither argument, since its bandwidth is fixed.
- E) bw_method selects the automatic rule and uses Scott's method by default.

**453.** What changes between the first violin plot and the second?

```python
sns.violinplot(x='price', data=df)
sns.violinplot(x='price', data=df, bw_adjust=0.5)
```

- A) The outline is a KDE with half the bandwidth, so it shows more bumps and detail.
- B) The violin is drawn at half its width, with the same outline shape.
- C) The violin covers only the lower half of the price data.
- D) The outline is a KDE with double the bandwidth, so it looks smoother.

**454.** In the Lecture 13 notebook, why is clip=(0, 80000) added to this KDE of used-car prices?

```python
sns.kdeplot(x='price', data=df, bw_method=0.5, clip=(0, 80000))
```

- A) clip removes the cars priced above 80000 from df before the estimate is computed.
- B) The large bandwidth spreads density to negative prices, so the curve is truncated to this range.
- C) clip caps the smoothing bandwidth so that it cannot exceed 80000 price units.
- D) Without clip, Seaborn would draw a histogram behind the curve as well as the KDE.

**455.** Which statements about truncating a KDE drawn with sns.kdeplot() match the Lecture 13 notebook? Select all that apply.  *(select all that apply)*

```python
sns.kdeplot(x='price', data=df, bw_method=0.5, clip=(0, 80000))
```

- A) clip= deletes the rows of the DataFrame that fall outside the given range.
- B) cut= truncates the curve automatically, based on its value and the bandwidth.
- C) levels= truncates the curve wherever the density falls below a set level.
- D) clip= truncates the curve to a specific range given as a tuple of values.

**456.** What does this call draw?

```python
sns.kdeplot(x='price', y='mileage', data=df)
```

- A) A contour plot of the two-dimensional density of price and mileage
- B) A scatterplot of mileage against price with a fitted regression line
- C) A heat map of the average mileage of the cars in each price bin
- D) Two overlaid one-dimensional density curves, one for price and one for mileage

**457.** Which statements about the arguments in this two-dimensional KDE call are correct, according to the Lecture 13 notebook? Select all that apply.  *(select all that apply)*

```python
sns.kdeplot(x='price', y='mileage', data=df, fill=True, levels=6, hue='transmission')
```

- A) fill=True shades the different levels of the plot.
- B) fill=True replaces the contours with a scatter of the raw points.
- C) levels=6 specifies the number of contours to plot.
- D) hue='transmission' colours the density by transmission category.
- E) levels=6 multiplies the smoothing bandwidth by 6.

**458.** The Lecture 13 notebook runs the three calls below on the filtered Toyota data. Which findings does the notebook report? Select all that apply.  *(select all that apply)*

```python
sns.scatterplot(x='price', y='mileage', data=df)
sns.kdeplot(x='price', y='mileage', data=df)
sns.kdeplot(x='price', y='mileage', data=df, hue='transmission')
```

- A) Both peaks lie at the same price, but at different mileages.
- B) Both peaks lie at about the same mileage, but at different prices.
- C) The contour plot shows two density peaks.
- D) The two peaks were already obvious in the scatterplot.
- E) With hue, one peak is driven mainly by manual cars and the other by automatic cars.

**459.** Assume df is the used-cars DataFrame from Lecture 13. One line in this cell raises an error. Which one, and why?

```python
df = df[(df.brand == 'Toyota') & (df.transmission.isin(['Manual', 'Automatic']))]
sns.scatterplot(x='price', y='mileage', data=df)
sns.kdeplot(x='price', y='mileage', data=df, hue=transmission)
sns.kdeplot(x='price', data=df, bw_adjust=3, fill=True)
```

- A) Line 1: two conditions cannot be combined with & inside df[...].
- B) Line 2: scatterplot cannot take both x= and y= as column names.
- C) Line 3: hue=transmission is an undefined Python name; it must be the string 'transmission'.
- D) Line 4: bw_adjust and fill cannot be used in the same kdeplot call.

**460.** The Lecture 13 notebook restricts the used-cars data to Toyota cars whose transmission is Manual or Automatic. Which line does this correctly?

- A) df = df[df.brand == 'Toyota' and df.transmission in ['Manual', 'Automatic']]
- B) df = df[(df.brand == 'Toyota') | (df.transmission.isin(['Manual', 'Automatic']))]
- C) df = df[(df.brand == 'Toyota') & (df.transmission == ['Manual', 'Automatic'])]
- D) df = df[(df.brand == 'Toyota') & (df.transmission.isin(['Manual', 'Automatic']))]

**461.** Early in the Lecture 13 notebook this line is run on the used-cars data. What does it return?

```python
df.transmission.unique()
```

- A) The number of rows for each transmission type
- B) The rows of df that have a transmission value no other row has
- C) The distinct values that appear in the transmission column
- D) True if every row has a different transmission value

**462.** Lecture 13 introduces contour plots with a topographic map and a function f(x, y) that has two peaks. Which statements about contour plots are correct? Select all that apply.  *(select all that apply)*

- A) Contour lines for different values cross one another at each peak.
- B) A surface with two peaks shows up as two sets of closed curves, one around each peak.
- C) Every contour line encloses the same number of data points.
- D) Each contour line joins the points where the function has one constant value, such as f(x, y) = 0.1.
- E) On a topographic map, closely spaced contour lines mark steep ground such as hills.

**463.** A Lecture 13 figure shows filled contours of a function whose value falls from about 80 at the lower-left corner to below 0 inside an oval on the right. An orange zig-zag line starts on an outer contour at the lower left and ends inside the innermost oval. What does the orange line show?

- A) The decision boundary between two clusters of data points
- B) The single contour on which the function equals its mean value
- C) The KDE of a sample as its bandwidth is gradually increased
- D) The steps of gradient descent from initialization to the minimum

**464.** Lecture 13 ends with the multivariate Gaussian N(x; μ, Σ). For the two-dimensional surface drawn with μ = [0.5, 0.5] and Σ = [[0.2, 0], [0, 0.2]], which statement is correct?

- A) μ is the covariance matrix and Σ is the mean vector; the peak is at (0.2, 0.2).
- B) μ is the mean vector and Σ is the covariance matrix; the peak is at (0.5, 0.5).
- C) μ is the mean vector and Σ is the bandwidth vector; the peak is at (0, 0).
- D) μ is the kernel centre and Σ is the sample size; the surface has two peaks.

**465.** According to the Lecture 13 notebook, what can go wrong when the smoothing bandwidth of a KDE is badly chosen? Select all that apply.  *(select all that apply)*

- A) Too large: impossible values, such as negative prices, can get non-zero density.
- B) Too large: the shape of the distribution is lost as all the points are blended together.
- C) Too large: extra peaks appear that are not present in the data.
- D) Too small: the curve no longer integrates to 1, so it stops being a density.
- E) Too small: individual data points become visible again, since neighbouring kernels barely overlap.


## L14 Colour

**466.** Lecture 14 opens with three things that colours do in a visualization. Which are they? Select all that apply.  *(select all that apply)*

- A) Imply significance
- B) Guarantee the chart suits colour-blind readers
- C) Provide meaning to your data
- D) Help organize your display
- E) Replace the need for axis labels

**467.** Lecture 14 names three main types of colour models. Which list matches the lecture?

- A) Additive, subtractive and intuitive (perceptual)
- B) Primary, secondary and tertiary
- C) Sequential, diverging and qualitative
- D) Nominal, ordinal and quantitative

**468.** In the additive (RGB) model, which mixtures of light at full intensity are correct, according to Lecture 14? Select all that apply.  *(select all that apply)*

- A) Red + green = yellow
- B) Red + green = cyan
- C) Green + blue = cyan
- D) Red + blue = magenta
- E) Red + green + blue = black

**469.** Which statements about the additive (RGB) colour model are correct, according to Lecture 14? Select all that apply.  *(select all that apply)*

- A) The absence of colour, written (0, 0, 0), is black.
- B) Mixing all three primary colours at full intensity produces white.
- C) Each colour is described by a hue angle and a lightness percentage.
- D) It is the model used on digital displays such as monitors and phones.
- E) It is the model used by printers that lay dots of ink on paper.

**470.** A colour is written in hex as #880088. Using the #RRGGBB convention from Lecture 14, what are its decimal R, G and B values?

- A) (88, 0, 88)
- B) (128, 0, 128)
- C) (136, 0, 136)
- D) (0, 136, 0)

**471.** Which statements about hex colour codes of the form #RRGGBB are correct, according to Lecture 14? Select all that apply.  *(select all that apply)*

- A) Each channel can take 256 values, from 00 to FF.
- B) #FFFF00 is pure blue.
- C) FF is 15 × 16 + 15 = 255 in decimal.
- D) Each channel is written with two hex digits.
- E) The hex digit A stands for the decimal value 11.

**472.** Using the #RRGGBB convention from Lecture 14, what colour is the line drawn by this call?

```python
plt.plot(x, y, color='#00FF00')
```

- A) Pure red
- B) Pure green
- C) Yellow
- D) Pure blue

**473.** In the subtractive model each ink absorbs part of the light: cyan absorbs red, magenta absorbs green and yellow absorbs blue. Which ink mixtures are correct, according to Lecture 14? Select all that apply.  *(select all that apply)*

- A) Cyan + magenta = blue
- B) Magenta + yellow = red
- C) Magenta + yellow = blue
- D) Cyan + magenta = green
- E) Cyan + yellow = green

**474.** Which statements about the subtractive (CMYK) colour model are correct, according to Lecture 14? Select all that apply.  *(select all that apply)*

- A) Magenta ink absorbs blue light.
- B) Mixing all the inks produces white, just as with light.
- C) With no ink, you see the white of the paper.
- D) It is the model used for printing with ink.
- E) K (black) is added for deeper blacks and detail.
- F) Cyan, magenta and yellow together absorb red, green and blue, giving black.

**475.** In the HSL model, a colour has hue 240° (blue), lightness 50% and saturation 0%. What does it look like, according to Lecture 14?

- A) Black
- B) A pure, vivid blue
- C) White
- D) A mid grey with no colour

**476.** Which statements about the HSL model match Lecture 14? Select all that apply.  *(select all that apply)*

- A) Hue is the 'colour' itself, given as an angle from 0° to 360°.
- B) Lightness runs from 0% (black) through 50% (mid tone) to 100% (white).
- C) Saturation at 100% always gives white, whatever the hue.
- D) Lightness is measured as an angle around the colour wheel.
- E) A hue of 240° is blue, and hues of 0° and 360° are both red.
- F) Saturation is the 'colourfulness' of the hue, from 0% (no colour) to 100% (pure colour).

**477.** Lecture 14 groups several colour models as intuitive or perceptual. Which of these belong to that group? Select all that apply.  *(select all that apply)*

- A) HCL (hue, chroma, luminance)
- B) CMYK (cyan, magenta, yellow, black)
- C) HSL (hue, saturation, lightness)
- D) RGB (red, green, blue)
- E) HSV (hue, saturation, value)

**478.** According to Lecture 14, what is typically the approach for differentiating the values of a quantitative scale with colour?

- A) Varying the lightness of a single hue
- B) Varying the hue across the full rainbow
- C) Varying the texture while keeping one colour
- D) Assigning a distinct hue to every value

**479.** Why are the colours of a quantitative scale often divided into discrete classes or intervals, according to Lecture 14?

- A) To maximize the efficiency of judging absolute values
- B) To reduce the number of colours a printer needs
- C) To turn the quantitative variable into a nominal one
- D) To make the chart readable for colour-blind viewers

**480.** You are mapping each region's temperature as its difference from the 30-year average, so values lie both above and below a meaningful midpoint. Which colour scale does Lecture 14 recommend for this?

- A) A qualitative palette: 10 to 12 distinct hues for the regions
- B) A converging scale: a single hue running from light to dark
- C) A rainbow scale: each value is given a hue of its own
- D) A diverging scale: two hues that get darker away from the average

**481.** Which statements about diverging colour scales are correct, according to Lecture 14? Select all that apply.  *(select all that apply)*

- A) The central value is often zero, but can be an average or another meaningful value.
- B) The two sides must always have the same number of classes.
- C) They can be continuous or divided into discrete classes.
- D) They are intended for nominal categories that have no order.
- E) The lightness of two hues is varied on either side of some specific value.

**482.** A world map of recorded disease cases uses light blue for 'None' and six progressively darker reds for 1-49 up to 6,000 or more cases. How does Lecture 14 label this colour scheme?

- A) A rainbow colour scale
- B) A qualitative palette
- C) A non-symmetric diverging scale
- D) A single-hue converging scale

**483.** A map of Berlin colours each neighbourhood orange where new residents are the majority and blue where native Berliners are the majority. In both cases a darker colour means a higher proportion, from 50% up to 100%. What is the 'zero point' from which the two hues diverge?

- A) 0% new residents in the neighbourhood
- B) The 50% split between the two groups
- C) 100% native Berliners in the neighbourhood
- D) The city-wide share of new residents, 53%

**484.** A heat map has values between 42 and 83, except for one cell with the value 99. The colour scale runs from the observed minimum to the observed maximum, and almost every cell now looks equally pale. What problem does Lecture 14 identify here?

- A) The scale uses unequal value intervals.
- B) A diverging scale was used without a midpoint.
- C) Hue was used to represent quantitative data.
- D) An outlier may stretch the colour scale beyond meaning.

**485.** The scores in a heat map range from 42 to 83, but the colour bar is set to run from 0 to 100. Compared with a colour bar that runs from 42 to 83, what is the visible effect shown in Lecture 14?

- A) The cells span the whole scale, so the differences between them are exaggerated.
- B) The cells switch from one hue to two hues on either side of the value 50.
- C) The cells use only a narrow part of the scale, so they look much more alike.
- D) The cells are unchanged, since the colour bar limits do not affect the cells.

**486.** What does Lecture 14 say about using hue (a 'rainbow' scale) to represent quantitative data? Select all that apply.  *(select all that apply)*

- A) It is the preferred choice, since more hues let readers judge values more precisely.
- B) It can cause misinterpretation or difficulty interpreting meaning.
- C) The data may be faithfully represented, but the visuals are misleading, which is poor design.
- D) It is inherently wrong, because a rainbow scale always misstates the data values.
- E) It is a common mistake.
- F) Colour associations such as red = hot and blue = cold may attach meaning where none is present.

**487.** df_hm holds average prices, which are all positive and have no meaningful midpoint. From the colour map groups shown in Lecture 14, which value for cmap is a perceptually uniform sequential colour map suited to this data?

```python
sns.heatmap(data=df_hm, cmap=...)
```

- A) cmap='jet'
- B) cmap='viridis'
- C) cmap='hsv'
- D) cmap='tab10'

**488.** A temperature map has a legend that runs from purple and magenta at 14°C, through blues, greens, yellows and pinks, to reds and browns at 48°C. What specific problem does Lecture 14 point out with this legend?

- A) The cold hues (magenta, purple) can be confused with hot hues.
- B) The scale has too few classes to show any detail.
- C) The scale is diverging but has no labelled midpoint.
- D) The legend varies lightness when it should vary hue.

**489.** Two versions of a county map show the same classed quantitative variable. One gives each class a different hue (pinks, purples, blues, greens, yellows, oranges, browns); the other uses shades of grey. In the multi-hue version a sharp green-to-yellow boundary runs down the middle of the country. What is Lecture 14's point?

- A) The hue boundary can be confused for a strong gradient, so the grey version is the better one.
- B) Both versions are equally good, since they use the same class intervals.
- C) The grey version hides the data, so the multi-hue version is the better one.
- D) The multi-hue version is the better one, since it suits colour-blind readers.

**490.** Which statements about colouring categorical (nominal) data match Lecture 14? Select all that apply.  *(select all that apply)*

- A) Variation in hue is typically the approach for distinguishing categories.
- B) A converging scale of one hue is the usual choice for nominal categories.
- C) Texture or patterns can be added as an additional visual aid.
- D) A diverging scale should be used whenever there are over five categories.
- E) Lightness should be avoided, because the categories become hard to distinguish.

**491.** According to Lecture 14, roughly what is the maximum number of distinct hues to use for categories?

- A) About 3 to 4
- B) About 5 to 6
- C) About 20 to 25
- D) About 10 to 12

**492.** A chart has 25 categories, far more than the number of hues people can tell apart. Which remedies does Lecture 14 suggest? Select all that apply.  *(select all that apply)*

- A) Map the categories onto a continuous rainbow scale.
- B) Revisit the data to see whether you can filter or group differently.
- C) Use 25 lightness steps of a single hue.
- D) Add texture or patterns as an additional visual aid.
- E) Try using interactivity.

**493.** A stacked bar chart shows executive pay split into Salary, Bonus, Perks, Stock and Options. In one version the five components are five shades of blue-grey; in another they are five different hues. Which version does Lecture 14 mark as wrong, and why?

- A) The different-hue version: hue should be kept for quantitative data.
- B) The different-hue version: five hues are more than the recommended maximum.
- C) The single-hue version: a converging scale makes categories hard to distinguish.
- D) The single-hue version: stacked bars always require a diverging scale.

**494.** Survey answers run from Strongly disagree, Disagree, Neutral, Agree to Strongly agree. Which colour choice does Lecture 14 illustrate for this kind of ordinal data?

- A) Five unrelated hues, one for each answer
- B) A diverging scale with a pale neutral midpoint
- C) A rainbow scale running from red to violet
- D) One colour for all answers, with text labels

**495.** Which statements about colouring ordinal categorical data match Lecture 14? Select all that apply.  *(select all that apply)*

- A) Ordinal data are categorical data that can be ordered, such as Low < Medium < High.
- B) Lightness must be avoided, exactly as for nominal categories.
- C) A converging (sequential) or a diverging scale may be used to show the hierarchy.
- D) Because the data are ordered, colour choice can work much as it does for quantitative data.
- E) Each level should get an unrelated hue so that no order is implied.

**496.** What does Lecture 14 say about using colour to direct attention? Select all that apply.  *(select all that apply)*

- A) Grey should be avoided, because it carries no information.
- B) Grey can be powerful for de-emphasizing categories.
- C) Grey is the unsaturated form of a hue.
- D) Every category should get an equally bold colour so that none is favoured.
- E) Colour can be used to bring focus to important categories.
- F) A category in a brighter or bolder shade than the others stands out.

**497.** A horizontal bar chart of the share of CEOs by first name draws the bars for John, David, Robert, James, Michael and William in light grey, and one bar, 'All women', in dark magenta. What is colour doing in this chart?

- A) Encoding a quantitative variable with a converging scale
- B) Showing values above and below an average with two hues
- C) Distinguishing seven nominal categories by giving each a hue
- D) Bringing focus to one category while grey de-emphasizes the rest

**498.** Which techniques does Lecture 14 show for making colour choices work for colour-blind readers? Select all that apply.  *(select all that apply)*

- A) Use a rainbow scale so that every value has its own hue.
- B) Use different marker shapes or line styles for each group.
- C) Use textures or patterns to separate the categories.
- D) Add symbols, such as a cross and a tick, alongside the colour.
- E) Increase the saturation of the red and the green.
- F) Swap problematic red and green hues for alternative hues.

**499.** The ColorBrewer tool shown in Lecture 14 asks for the 'nature of your data'. Which three options does it offer?

- A) Additive, subtractive and perceptual
- B) Nominal, ordinal and interval
- C) Sequential, diverging and qualitative
- D) Light, medium and dark

**500.** Lecture 14 shows Matplotlib's 'perceptually uniform sequential' colormaps. Which of these are in that group? Select all that apply.  *(select all that apply)*

- A) jet
- B) cividis
- C) magma
- D) viridis
- E) hsv

**501.** scores is a table of values that all lie between 42 and 83. In terms of Lecture 14's discussion of the colour scale range, what is the effect of vmin=0 and vmax=100 here?

```python
sns.heatmap(data=scores, cmap='Blues', vmin=0, vmax=100)
```

- A) The colour scale is fitted to the observed values, so the contrast between cells is strongest.
- B) The colour scale covers the full range of observable values, so the cells look more alike.
- C) The values outside 0 to 100 are removed from scores before the plot is drawn.
- D) The colour scale becomes diverging, with its midpoint placed at the value 50.

**502.** change holds percentage changes, some negative and some positive, and the reader should see at once which side of zero each cell is on. Which value of cmap gives the kind of scale Lecture 14 recommends for this?

```python
sns.heatmap(data=change, cmap=..., center=0)
```

- A) cmap='RdBu'
- B) cmap='viridis'
- C) cmap='tab10'
- D) cmap='Blues'

**503.** brand has six unordered categories, and some readers are colour-blind. Which palette, from the Seaborn palettes shown in Lecture 14, suits the hue variable best?

```python
sns.scatterplot(x='price', y='mileage', hue='brand', data=df, palette=...)
```

- A) palette='Blues'
- B) palette='RdBu'
- C) palette='viridis'
- D) palette='colorblind'


## L15 Annotations

**504.** Lecture 15 labels the common annotation devices on an example sales chart. Which of the following are among them? Select all that apply.  *(select all that apply)*

- A) User guide
- B) Kernel bandwidth
- C) Dendrogram linkage
- D) Callouts
- E) Footnotes
- F) Guidelines / gridlines

**505.** Lecture 15 shows four title styles on the same sales chart. Which style is the title 'Sales Peaked in April, Then Declined'?

- A) Statement
- B) Descriptive
- C) Question
- D) Artistic

**506.** Which pairings of title and title style match the sales example in Lecture 15? Select all that apply.  *(select all that apply)*

- A) 'The April High': statement
- B) 'Monthly Sales from January to June': descriptive
- C) 'The April High': artistic
- D) 'Why Did Sales Drop After April?': question
- E) 'Sales Peaked in April, Then Declined': descriptive

**507.** Lecture 15 classifies the titles of several published graphics. Which pairings match the lecture? Select all that apply.  *(select all that apply)*

- A) 'An Interactive Visualization of Every Line in Hamilton': descriptive
- B) 'What's Really Warming the World?': descriptive
- C) 'Alastair Cook towers above all other English test batsmen': statement
- D) 'What's Really Warming the World?': question
- E) 'Migration Waves': statement
- F) 'Migration Waves': artistic

**508.** Your chart is for a slide deck, and you want the title itself to tell the audience the main finding, for example that revenue fell after a price change. Which title style from Lecture 15 fits best?

- A) A descriptive title that names the variables shown
- B) A statement title that states the finding directly
- C) An artistic title that sets a mood for the slide
- D) A question title that asks what happened to revenue

**509.** A line chart titled 'Monthly Sales' has tick labels 0 to 100 on the vertical axis and Jan to Jun on the horizontal axis, but nothing else next to either axis. Lecture 15 marks it as wrong. What is missing?

- A) A legend, which every chart needs even with one series
- B) A footnote giving the date the chart was produced
- C) Axis labels such as 'Sales (in 000s)' and 'Month'
- D) Gridlines on both axes, which are always required

**510.** Which annotation devices from Lecture 15 do the three ax.set_ lines add to this heat map, and which title style is used?

```python
ax = sns.heatmap(data=df_hm, cmap='mako')
ax.set_xlabel('Year')
ax.set_ylabel('Brand')
ax.set_title('Used Car Prices Rise With Brand Prestige')
```

- A) Axis labels and a statement title
- B) A legend and a descriptive title
- C) Callouts and a question title
- D) Footnotes and an artistic title

**511.** A scatterplot's x-axis shows the tick labels 0.0, 0.3, 0.6 and so on up to 1.8, with a small '1e6' at the end of the axis. What does Lecture 15 recommend instead?

- A) Keep the labels and move the '1e6' into the chart title
- B) Switch the axis to a logarithmic scale
- C) Remove the tick labels and rely on gridlines
- D) Use labels such as 300K, 600K, 1.2M and 1.8M

**512.** Lecture 15 compares two versions of a scatterplot's x-axis. One has a tick label at every 0.1 from 0.0 to 1.7 with a small '1e6' at the end of the axis; the other has ticks at 0, 300K, 600K and so on up to 1.8M. Which statements match the lecture? Select all that apply.  *(select all that apply)*

- A) Crowding of tick marks should be reduced by using fewer ticks.
- B) Scientific notation such as '1e6' is hard to parse.
- C) Labels such as 300K and 1.2M are easier to interpret.
- D) Tick labels should be dropped whenever an axis has a label.
- E) Adding more tick marks always makes a chart easier to read.

**513.** Lecture 15 shows several ways of providing a legend. Which approaches are named in the lecture? Select all that apply.  *(select all that apply)*

- A) A legend in the footnote, listed with the data source
- B) An in-place legend, with labels placed next to the data
- C) A traditional legend in a box beside or above the plot
- D) A legend as another chart
- E) A legend in the gridlines, with one gridline per series
- F) A legend in the title, with series names coloured to match

**514.** A chart's title reads 'Monthly Sales: Product A, Product B, Product C', with each product name printed in the colour of its line, and there is no separate legend box. Which legend approach from Lecture 15 is this?

- A) Traditional
- B) In-place
- C) In title
- D) Legend as another chart

**515.** In a line chart of cumulative runs scored by English batsmen, each highlighted line has the player's name and batting average written beside the end of the line, in the line's colour (for example 'Root 50.9'). Which legend approach is this, according to Lecture 15?

- A) A traditional legend
- B) An in-place legend
- C) A user guide
- D) A legend in the title

**516.** Which of the following does Lecture 15 present under 'chart guidelines'? Select all that apply.  *(select all that apply)*

- A) Tick marks
- B) Gridlines on one or both axes
- C) Footnotes
- D) Reference lines
- E) Captions

**517.** months and sales hold the six monthly values of Lecture 15's sales example. Which chart guideline from the lecture does the last line add?

```python
fig, ax = plt.subplots()
ax.plot(months, sales, marker='o')
ax.axhline(60, color='red', linestyle='--')
```

- A) Y-axis gridlines: a dashed line at every y tick
- B) A reference line: one dashed horizontal line at 60
- C) A tick mark: one extra tick placed at 60
- D) A callout: a text box with an arrow at 60

**518.** months and sales hold the six monthly values of Lecture 15's sales example. Which annotation devices from the lecture does this code add to the line chart? Select all that apply.  *(select all that apply)*

```python
fig, ax = plt.subplots()
ax.plot(months, sales, marker='o')
ax.grid(axis='y', linestyle='--')
ax.axhline(60, color='red', linestyle='--')
ax.set_xlabel('Month')
ax.set_ylabel('Sales (in 000s)')
```

- A) Axis labels
- B) A callout
- C) A reference line at 60
- D) A legend
- E) A title
- F) Y-axis gridlines

**519.** A scatterplot of likes against views for a channel's videos includes a grey diagonal line from the origin, labelled '240:1 views:likes'. Most points lie above the line. What is the role of the line?

- A) It is a regression line fitted to the points, for prediction.
- B) It is an x-axis gridline marking the average number of views.
- C) It is an in-place legend that identifies the channel.
- D) It is a reference line for comparing videos with a fixed ratio.

**520.** How does Lecture 15 define a user guide?

- A) A list of the data sources, credits and copyright information
- B) A short sentence stating the main takeaway of the chart
- C) Instructions on how to read the plot or use its interactivity features
- D) A text label attached to one data point by a line or arrow

**521.** Which statements about user guides are correct, according to Lecture 15? Select all that apply.  *(select all that apply)*

- A) They should repeat the data source and the date of production.
- B) They can explain interactions such as hover, drag and scroll.
- C) They are only useful for interactive charts, never for static ones.
- D) The level of instruction depends on the audience and on what you can assume about their knowledge or ability.
- E) They could be a paragraph of text or just a few short words.

**522.** A magazine graphic about satellites includes a block headed 'How to read the chart', which says that dot size represents mass, dot colour indicates category, symbol indicates class and shade indicates launch date. Which annotation device is this block?

- A) A user guide
- B) A callout
- C) A footnote
- D) A statement title

**523.** Which statements about captions match Lecture 15? Select all that apply.  *(select all that apply)*

- A) Bold font can be used inside an explanatory caption to stress a key phrase.
- B) Captions in scientific papers can be quite explanatory.
- C) A caption must be a single word, so that it does not compete with the title.
- D) A caption is the place for copyright and confidentiality notices.
- E) A caption can be placed at the bottom, at the side or at the top of the chart.

**524.** In a scatterplot of countries, a short text block reading 'Haiti: The devastating earthquake in January 2010 reduced average male life expectancy to 32.5 years' is joined by a thin line to one isolated dot. What is this annotation device called in Lecture 15?

- A) A footnote
- B) A user guide
- C) A legend
- D) A callout

**525.** On a line chart whose x positions are 0 to 5 for Jan to Jun, what does this call add?

```python
ax.annotate('Peak: 85', xy=(3, 85), xytext=(4, 95),
            arrowprops=dict(arrowstyle='->'))
```

- A) The text 'Peak: 85' at (3, 85), with an arrow pointing to (4, 95)
- B) The text 'Peak: 85' at (4, 95), with an arrow pointing to the point (3, 85)
- C) A new data point at (3, 85), joined to (4, 95) by a line segment
- D) The text 'Peak: 85' in the legend, next to an arrow symbol

**526.** According to Lecture 15, which kinds of information belong in footnotes? Select all that apply.  *(select all that apply)*

- A) Instructions for hovering, dragging and zooming
- B) Time or date stamps indicating the moment of production
- C) Data sources for your raw data
- D) Usage information, such as copyright or confidentiality
- E) The main message of the chart, written as a statement
- F) Credits listing authors, main contributors or methods of contact

**527.** A footnote contains the line 'Inspired by Tufte (2001)'. Which footnote category from Lecture 15 does this line fall under?

- A) Attribution, since it recognizes someone else's work or ideas
- B) Source, since it names where the raw data came from
- C) Usage, since it states the copyright terms of the chart
- D) Credit, since it lists the authors who made the chart

**528.** You are finishing a sales chart. Which pairings of content and annotation device follow Lecture 15? Select all that apply.  *(select all that apply)*

- A) 'Sales Peaked in April, Then Declined' above the plot: a footnote
- B) 'Hover: see value. Scroll: zoom.' in a small box: a user guide
- C) 'Sales (in 000s)' beside the vertical axis: a caption
- D) 'Peak: 85' with an arrow to the April point: a callout
- E) 'Source: Company Report, 2025' under the figure: a footnote

**529.** Which statements about fonts in annotations match Lecture 15? Select all that apply.  *(select all that apply)*

- A) Choice of font affects legibility and coordination with the visualization.
- B) Changing fonts too often introduces visual complexity.
- C) Each annotation should use a different font family, to keep them apart.
- D) Tick labels should always be bold and italic, to match the title.
- E) Bold, italicized or larger fonts can be used to add emphasis.
- F) Emphasis is lost if everything is emphasized.

**530.** A chart's title is in bold, italic, underlined capitals, and its month tick labels alternate between italic and bold italic. Lecture 15 marks it as wrong. Which principle does it break?

- A) Scientific notation is hard to parse.
- B) Every chart needs a reference line.
- C) Emphasis is lost if everything is emphasized.
- D) A legend should be placed in the title.

**531.** A chart lists fourteen occupations in grey monospaced capitals. Only 'DOCTOR' is printed in bold black, and a note with a curved arrow explains that women make up 39% of doctors but only 7% of the generated images. What is the bold font doing?

- A) Marking the occupation with the highest income
- B) Adding emphasis to the one item the note is about
- C) Acting as the chart's legend for the bar shading
- D) Showing that 'DOCTOR' is a different type of data

**532.** Under 'Audience', which considerations does Lecture 15 list for deciding how to annotate? Select all that apply.  *(select all that apply)*

- A) Knowledge of the subject matter
- B) Which colour palette the audience likes best
- C) How many charts the audience has already seen
- D) Ability to interpret the meaning of the data
- E) Familiarity with the chart type (how hard is it to learn?)

**533.** Which statements match the general advice on annotation at the end of Lecture 15? Select all that apply.  *(select all that apply)*

- A) Explanatory purpose: use more annotations to achieve the intended message.
- B) Reading tone: use more annotations for precise value reading.
- C) Audience: the amount of annotation should not depend on who reads the chart.
- D) Exploratory purpose: use user guides and light annotations, such as guidelines.
- E) Exploratory purpose: use a statement title and a callout on every point.
- F) Focus: ask whether there are particular items that need to be emphasized.

**534.** A chart is meant for precise value reading, so the designer prints the value (40K, 52K, 64K and so on) beside every data point. Under which heading of Lecture 15's general advice does this fall?

- A) Purpose: exploratory, so use light annotations and user guides
- B) Focus: emphasize the one item that matters most to the story
- C) Tone: reading, so use more annotations for precise value reading
- D) Audience: an unfamiliar chart type, so explain how to read it

**535.** A chart has the title 'Sales Peaked in April, Then Declined', a callout 'Peak: 85K (Apr)', a second callout 'Decline (-29% from Apr to May)' and a shaded band between April and May. Which purpose does this level of annotation suit, according to Lecture 15?

- A) Exploratory: let readers find patterns for themselves
- B) Decorative: fill the empty space around the plot
- C) Archival: record the sources of the data
- D) Explanatory: deliver the intended message

**536.** On Lecture 15's annotated example, the sentence 'Monthly sales increased to a peak in April, then declined by ~25% in May.' sits under the plot, while a box reading 'Peak: 85' points with an arrow at the April data point. Which pair of devices are these, in that order?

- A) A caption and a callout
- B) A footnote and a legend
- C) A title and a user guide
- D) A user guide and a gridline

**537.** Which of Lecture 15's legend approaches does this code produce?

```python
fig, ax = plt.subplots()
ax.plot(months, a, label='Product A')
ax.plot(months, b, label='Product B')
ax.legend()
```

- A) An in-place legend, with each name written at the end of its line
- B) A legend in the title, with the names coloured to match the lines
- C) A legend as another chart, drawn in a second set of axes
- D) A traditional legend, a box listing each line sample with its name

**538.** x holds the positions 0 to 5 and a holds the six monthly values of Product A. No ax.legend() is called. Which legend approach from Lecture 15 does the second line implement?

```python
ax.plot(x, a, color='tab:blue')
ax.text(x[-1] + 0.1, a[-1], 'Product A', color='tab:blue')
```

- A) A traditional legend
- B) An in-place legend
- C) A legend in the title
- D) A user guide

**539.** fig.text() places text in figure coordinates, where (0, 0) is the bottom-left corner of the figure and (1, 1) the top-right. Which annotation device from Lecture 15 does this line add, and which kind of information does it carry?

```python
fig.text(0.01, 0.01, 'Source: Company Report, 2025', fontsize=8)
```

- A) A footnote, carrying the data source
- B) A title, carrying the main message of the chart
- C) A user guide, carrying instructions for reading the chart
- D) A callout, carrying an explanation of one data point


## L16 Heat and cluster maps

**540.** Which statements about heat maps match Lecture 16? Select all that apply.  *(select all that apply)*

- A) They mainly give an overall sense of patterns or order of magnitude.
- B) Each cell of the table is coloured to indicate its value.
- C) They have two categorical axes that form a tabular layout of value pairs.
- D) They need two quantitative axes, like a scatterplot.
- E) They are the best choice for reading exact values.

**541.** According to Lecture 16, what are heat maps mainly for?

- A) Reading the exact value of each individual cell
- B) Showing the full distribution of one variable
- C) Giving an overall sense of patterns or order of magnitude
- D) Comparing the parts of a whole across categories

**542.** According to Lecture 16, which statements about the pattern that emerges in a heat map are correct? Select all that apply.  *(select all that apply)*

- A) It is fixed by the data, so re-ordering rows cannot change it.
- B) It is strongly affected by the sorting of values along each axis.
- C) Nominal categories have no inherent order, so you have flexibility in ordering them.
- D) It is strongly affected by the choice of colour palette.
- E) Ordinal categories can be re-ordered as freely as nominal ones.

**543.** A heat map has car brands on the rows and the years 2009 to 2019 on the columns. Following Lecture 16, which axis can you re-order freely to look for a clearer pattern?

- A) The brands, because they are nominal categories with no inherent order
- B) Neither axis, because a heat map must keep the order of the data file
- C) Both axes equally, because order never carries meaning
- D) The years, because time has no inherent order

**544.** A Lecture 16 slide shows the same data as two heat maps with the same colours. In one, light and dark cells are scattered with no visible structure; in the other, cells of similar shade sit next to one another and a clear gradient appears. What differs between the two?

- A) The second uses a diverging palette in place of a converging one.
- B) The second has had its outlier cells removed from the data.
- C) The second has its rows and columns sorted by value.
- D) The second shows averages where the first shows counts.

**545.** A heat map of average daily births has the days 1 to 31 as rows and the twelve months as columns; darker cells mean more births. The darkest cells are in the second half of the September column, and a few cells are blank, such as row 30 in the February column. Which readings are sound? Select all that apply.  *(select all that apply)*

- A) The blank cells are days on which no babies were born.
- B) The blank cells are dates that do not exist, such as 30 February.
- C) The exact number of births on 14 March can be read off precisely from its colour.
- D) The chart is suited to seeing the overall seasonal pattern at a glance.
- E) Late September has the highest average number of daily births.

**546.** A chart is laid out as a table with categories on both axes. It draws a circle in each cell, with the circle's size and colour showing a percentage that is also printed beside it. In which chart family does Lecture 16 present this design?

- A) Scatterplots, since it is built from circular markers
- B) Heat maps, since it is a table of value pairs encoded by colour
- C) Dendrograms, since the items are arranged in a grid
- D) Histograms, since each circle stands for a count

**547.** A heat map from a scientific paper prints the count inside every cell as well as colouring the cell. Which limitation of heat maps noted in Lecture 16 does this printing address?

- A) Heat maps cannot show more than two categories.
- B) Heat maps hide the order of the categories.
- C) Heat maps cannot be drawn with a diverging palette.
- D) Heat maps are less suited to reading specific values.

**548.** According to Lecture 16, what turns a heat map into a cluster map (clustergram)?

- A) A dendrogram is present along one or both axes.
- B) The cells are replaced by sized circles.
- C) A colour bar is added beside the cells.
- D) The values are printed inside every cell.

**549.** Which statements about cluster maps match Lecture 16? Select all that apply.  *(select all that apply)*

- A) The pattern in the heat map is reinforced by the hierarchical clustering shown in the dendrogram.
- B) The dendrograms show the hierarchical connections between the items of the heat map.
- C) The combination allows for deeper analysis of the patterns.
- D) A cluster map keeps the rows in the order of the input table.
- E) A cluster map needs data in long format, with x= and y= column names.

**550.** A gene-expression clustergram has genes as rows and samples as columns. Its colour scale runs from bright green (a more than 8-fold difference in one direction) through black (a 1:1 ratio) to bright red (a more than 8-fold difference in the other direction), and a tree on the left joins the rows into groups. Which description is correct?

- A) A converging scale of one hue; the tree shows the order of the input file.
- B) A qualitative palette with three categories; the tree is a legend for them.
- C) A rainbow scale across all hues; the tree shows the range of each row.
- D) A diverging scale centred on the 1:1 ratio; the tree groups rows with similar patterns.

**551.** The Lecture 16 notebook starts from the used-cars data with this line. How many different years can appear in df_hm?

```python
df_hm = df[(df.year >= 2009) & (df.year <= 2019)]
```

- A) 9
- B) 10
- C) 11
- D) 12

**552.** df_hm holds one row per used car. What does it hold after this line from the Lecture 16 notebook?

```python
df_hm = df_hm[['brand', 'year', 'price']].groupby(['brand', 'year']).mean().reset_index()
```

- A) One row per brand, with one column of prices for every year
- B) One row per brand and year pair, with columns brand, year and mean price
- C) One row per car, with the brand's mean price added as a column
- D) One row in total, holding the mean price of all the cars

**553.** In this line from the Lecture 16 notebook, what does .reset_index() do to the result of the groupby?

```python
df_hm = df_hm[['brand', 'year', 'price']].groupby(['brand', 'year']).mean().reset_index()
```

- A) It sorts the brands into alphabetical order.
- B) It reshapes the table so that each year becomes a column.
- C) It deletes the brand and year information, keeping only price.
- D) It moves brand and year out of the index and back into ordinary columns.

**554.** df_hm has the columns brand, year and price, with one row per brand and year. Which call arranges it for the heat map in the Lecture 16 notebook, with brands down the side and years across the top?

- A) df_hm.pivot(index='year', columns='brand', values='price')
- B) df_hm.pivot(index='price', columns='year', values='brand')
- C) df_hm.pivot(index='brand', columns='year', values='price')
- D) df_hm.pivot(index='brand', columns='price', values='year')

**555.** After the three lines below from the Lecture 16 notebook, which statements about df_hm are correct? Select all that apply.  *(select all that apply)*

```python
df_hm = df[(df.year >= 2009) & (df.year <= 2019)]
df_hm = df_hm[['brand', 'year', 'price']].groupby(['brand', 'year']).mean().reset_index()
df_hm = df_hm.pivot(index='brand', columns='year', values='price')
```

- A) Each column is a year from 2009 to 2019.
- B) Each cell holds the average price for one brand in one year.
- C) Each row is a single used car.
- D) Each row is a car brand.
- E) It has three columns: brand, year and price.

**556.** df is the raw used-cars table (one row per car) and df_hm is the pivoted table of average prices (brands by years). According to the Lecture 16 notebook, which of these calls are written correctly for these functions? Select all that apply.  *(select all that apply)*

- A) sns.heatmap(data=df_hm)
- B) sns.heatmap(data=df_hm, cmap='mako')
- C) sns.heatmap(x='year', y='brand', data=df)
- D) sns.clustermap(data=df_hm, cmap='mako')
- E) sns.heatmap(data=df_hm, palette='mako')

**557.** df_hm is the pivoted table of average prices from Lecture 16. One line in this cell fails. Which one, and why?

```python
sns.heatmap(data=df_hm)
ax = sns.heatmap(data=df_hm, palette='mako')
ax.set_xlabel('')
ax.set_title('Used Car Prices')
```

- A) Line 1: heatmap() needs x= and y= as well as data=.
- B) Line 2: heatmaps do not use palette=; the colours are set with cmap=.
- C) Line 3: set_xlabel() cannot be given an empty string.
- D) Line 4: a heat map cannot have a title.

**558.** Why does sns.heatmap() take cmap= and not palette=, according to the Lecture 16 notebook?

```python
ax = sns.heatmap(data=df_hm, cmap='mako')
```

- A) A palette is a discrete list of specific colours, whereas a colour map is a continuous change in colour.
- B) A palette is continuous, whereas a colour map is a discrete list of specific colours.
- C) palette= only works with Matplotlib functions, whereas cmap= only works with Seaborn ones.
- D) palette= is for quantitative data, whereas cmap= is for categorical data.

**559.** What do the last three lines of this cell from the Lecture 16 notebook do to the heat map?

```python
ax = sns.heatmap(data=df_hm, cmap='mako')
ax.set_xlabel('')
ax.set_ylabel('')
ax.set_title('Used Car Prices')
```

- A) They remove the tick labels of both axes and the colour bar.
- B) They rename the brands and the years shown on the axes.
- C) They add a legend, a caption and a footnote to the figure.
- D) They remove the two axis labels and add the title 'Used Car Prices'.

**560.** df_hm has brands as rows and the years 2009 to 2019 as columns. Which statements about this line from the Lecture 16 notebook are correct? Select all that apply.  *(select all that apply)*

```python
df_hm = df_hm.sort_values(by=2019, ascending=False)
```

- A) The year columns are re-ordered so that 2019 comes first.
- B) The brand with the highest 2019 average price comes first.
- C) The rows are sorted by the values in the column labelled 2019.
- D) Only the 2019 column is kept; the other years are dropped.
- E) The brands go from alphabetical order to ranked order.

**561.** After the brands in the Lecture 16 heat map are put in ranked order instead of alphabetical order, what does the notebook say is clearly seen?

```python
df_hm = df_hm.sort_values(by=2019, ascending=False)
sns.heatmap(data=df_hm, cmap='mako')
```

- A) Used-car prices were the same for every brand in 2019.
- B) The higher-end car brands sell for higher values.
- C) Alphabetical order gives the clearest pattern of all.
- D) The cheapest brands have the most cars for sale.

**562.** Compared with sns.heatmap(data=df_hm, cmap='mako'), what does this call from the Lecture 16 notebook add or change? Select all that apply.  *(select all that apply)*

```python
sns.clustermap(data=df_hm, cmap='mako')
```

- A) The rows and columns are arranged by the clustering, not by the order in df_hm.
- B) The items along both axes are hierarchically clustered together.
- C) The data must first be converted back to long format.
- D) The colour of each cell now shows the cluster number, not the price.
- E) Dendrograms are drawn along the axes of the heat map.

**563.** In the cluster map of average used-car prices in the Lecture 16 notebook, which grouping of brands does the notebook report?

```python
sns.clustermap(data=df_hm, cmap='mako')
```

- A) Every brand forms its own cluster, with no larger groups.
- B) Toyota, Ford and Hyundai form one cluster; the other brands form a second.
- C) Mercedes, Audi and BMW form one cluster; the other brands form a second.
- D) The brands cluster by the first letter of their name.

**564.** The Lecture 16 notebook draws the dendrogram on its own with this cell. Which statements are correct? Select all that apply.  *(select all that apply)*

```python
from scipy.cluster.hierarchy import dendrogram, linkage
Z = linkage(df_hm, 'single')
dendrogram(Z, labels=df_hm.index, orientation="right");
```

- A) labels=df_hm.index labels the leaves of the tree with the car brands.
- B) orientation="right" draws the tree sideways instead of top-down.
- C) linkage() and dendrogram() are Seaborn functions.
- D) linkage() is a clustering algorithm that builds clusters from the quantitative values in df_hm.
- E) dendrogram() also draws the coloured heat map cells beside the tree.

**565.** According to the Lecture 16 notebook, how is the dendrogram in Seaborn's clustermap() created?

```python
from scipy.cluster.hierarchy import dendrogram, linkage
Z = linkage(df_hm, 'single')
dendrogram(Z, labels=df_hm.index, orientation="right");
```

- A) With SciPy's hierarchical clustering functions
- B) With the fill_between() method of Matplotlib
- C) With the pivot() method of a pandas DataFrame
- D) With the kdeplot() function of Seaborn

**566.** A student wants the Lecture 16 heat map of average price by brand and year, but this cell does not produce it. What is missing?

```python
df_hm = df[(df.year >= 2009) & (df.year <= 2019)]
df_hm = df_hm[['brand', 'year', 'price']].groupby(['brand', 'year']).mean().reset_index()
sns.heatmap(data=df_hm, cmap='mako')
```

- A) A call to plt.show() after the heat map
- B) The argument kde=True in the heatmap call
- C) A pivot() that arranges the averages as a brand-by-year table
- D) A sort_values() call, since a heat map needs sorted rows

**567.** Which statements match the Lecture 16 notebook on preparing data for heat maps and cluster maps? Select all that apply.  *(select all that apply)*

```python
df_hm = df[(df.year >= 2009) & (df.year <= 2019)]
df_hm = df_hm[['brand', 'year', 'price']].groupby(['brand', 'year']).mean().reset_index()
df_hm = df_hm.pivot(index='brand', columns='year', values='price')
sns.heatmap(data=df_hm, cmap='mako')
```

- A) groupby() with mean() is used to compute the average price per brand and year.
- B) The raw table of cars is passed with x='year' and y='brand'.
- C) The colours are chosen with palette=, as in other Seaborn functions.
- D) The data must be in the same shape as the visualization.
- E) pivot() is used to re-arrange the data into the matrix shape.


## L17 Infographics

**568.** According to the lecture, what is an infographic?

- A) A combination of multiple visualizations in one composition that tells a story on one topic or related topics
- B) A single chart that has been decorated with icons and illustrations to attract a general audience
- C) A dashboard of independent charts that the viewer filters in order to find a story of their own in the data
- D) A written report on one topic in which the supporting charts are collected together in an appendix at the end

**569.** According to the lecture, in which situations is an infographic an appropriate choice? Select all that apply.  *(select all that apply)*

- A) When your medium permits the space to tell a more complete story
- B) When the viewer will only glance at the figure for a few seconds
- C) When your viewer has the time to digest that story
- D) When the figure must fit into one narrow column of a journal page
- E) When there is a single number to report and no context to give

**570.** According to the lecture, what form do infographics most often take?

- A) A poster
- B) A dashboard
- C) A slide deck
- D) A data table

**571.** Which of the following are typical elements of an infographic named in the lecture? Select all that apply.  *(select all that apply)*

- A) A title for the composition
- B) A dropdown menu that filters every chart at once
- C) Sentences or paragraphs explaining key points or providing auxiliary context
- D) Additional information such as authors, sources, or resources to learn more
- E) A full table of the raw data behind each of the charts

**572.** Which statement about infographics in a digital format matches the lecture?

- A) They are no longer infographics once any element responds to the viewer
- B) They may incorporate interactive elements in addition to the usual content
- C) They must be exported as a static image so that the layout cannot change
- D) They should drop all explanatory text because hover labels replace it

**573.** In the lecture's 'angle, frame and focus' guidance for infographics, what is the frame?

- A) The key element that the designer chooses to emphasize
- B) The perspective or main message that the infographic takes
- C) The overall structure and boundaries of the infographic
- D) The decorative border drawn around each individual chart

**574.** An infographic about a city includes a line chart of population for the five largest cities in the country. Four lines are drawn in light grey, and the city the poster is about is drawn in bold red with a red label. In the lecture's 'angle, frame and focus' terms, what is the designer doing with this chart?

- A) Changing the frame, because four of the five cities have been removed from the data
- B) Setting the angle, because a line chart was chosen instead of a bar chart
- C) Creating focus, because one key element is emphasized to guide the viewer
- D) Adding visual fluff, because colour is used where grey would be sufficient

**575.** An infographic carries the banner heading 'Impacts of Physical Activity', and every chart and text block under it supports that message. Which of the lecture's three terms does the banner heading represent?

- A) Focus, the key element to emphasize
- B) Frame, the overall structure and boundaries
- C) Angle, the perspective or main message
- D) Navigation, the order the sections are read in

**576.** Which statements match the lecture's advice 'Be creative, but keep it clear' for infographics? Select all that apply.  *(select all that apply)*

- A) Infographics can be artistic and creative
- B) Because an infographic is closer to art, accurate encodings matter less than visual appeal
- C) The rules of good data visualization still apply
- D) Avoid visual fluff that harms data integrity or makes the graphic hard to interpret
- E) Decorative 3D effects are encouraged whenever they make the poster more striking

**577.** A bar chart in an infographic is drawn with 3D bars, a gold ribbon wrapped around them, stars scattered over the plot area and a crown on the tallest bar. The lecture shows a chart like this under the label 'Visually Busy (Avoid)'. Which pieces of the lecture's advice does it go against? Select all that apply.  *(select all that apply)*

- A) Avoid visual fluff that harms data integrity or makes the chart hard to interpret
- B) Still use compelling, clear, accessible visualizations
- C) An infographic should contain at least three different chart types
- D) An infographic should not use bar charts for categorical comparisons

**578.** A poster places a line chart, a pie chart, a map and a bar chart in four separate boxes in a two-by-two grid. Nothing links the boxes: there is no reading order, no connecting text and no shared message. The lecture labels a layout like this 'Disconnected Pieces (Avoid)'. Which of its recommendations would address the problem? Select all that apply.  *(select all that apply)*

- A) Make the components fit together and complement each other
- B) Replace the four charts with one chart type repeated four times
- C) Keep the infographic easy to navigate
- D) Remove the map, because maps do not belong on a poster
- E) Arrange the pieces so that together they tell a complete story

**579.** In the lecture's example of a cohesive, complementary layout, a line chart labelled 'Trend', a donut chart labelled 'Composition' and a map labelled 'Geography' are joined by arrows and a bracket. What point is this example making?

- A) Each chart type should appear exactly once in any infographic
- B) Charts should be ordered from the simplest to the most complex
- C) Maps should always be placed last because they take longest to read
- D) Components that add different aspects combine into a complete story

**580.** An infographic on physical activity and well-being labels its sections with numbered badges: 1 Study Overview, 2 Question, 3 Main Result, 4 Key Insights, 5 Takeaway. The lecture shows it under the heading 'Ease of Navigation'. What is the main job of the numbers?

- A) They rank the sections by how reliable the data in each one is
- B) They tell the viewer how many charts the infographic contains
- C) They lead the viewer through the story in the intended order
- D) They replace the need for a title on the overall composition

**581.** A student poster titled 'The Space Race Goes Private' puts its title and section 1 at the bottom of the page, section 2 in the middle, and section 3 and the conclusion at the top, with a rocket trail drawn from bottom to top. Why do the numbered headings and the trail matter so much in this design?

- A) The poster uses a dark background, and numbered headings are the only text that stays legible on it
- B) The reading order runs against the usual top-to-bottom habit, so the viewer needs cues to navigate it
- C) The three charts share a single colour map, so numbers are needed to tell the charts apart
- D) Numbered sections are required whenever an infographic contains more than two charts

**582.** An infographic about a city starts with a country map that marks the city. A dashed line runs from that marker down to a map of the city's neighbourhoods, and another dashed line runs from one neighbourhood to a detailed map of that neighbourhood and then to a photo of a building in it. Which piece of the lecture's best-practice advice do these connecting lines serve?

- A) Avoid visual fluff, since lines are simpler than icons
- B) Use sensible defaults that the viewer can override
- C) Use a different colour map for every chart on the page
- D) Arrange pieces so they work together and are easy to navigate

**583.** Which statements match the lecture's advice on angle, frame and focus in an infographic? Select all that apply.  *(select all that apply)*

- A) Decide what elements should be in focus
- B) Give every element the same emphasis so that nothing is overlooked
- C) Use focus to guide the viewer through your infographic
- D) Use the frame, the overall structure and boundaries, to its strongest advantage
- E) The angle is the rotation applied to charts to fit them on the page

**584.** A student poster on space debris has three charts (a heat map, a sunburst chart and a stacked area chart). Each chart sits under a heading written as a question ('Where is the risk greatest?', 'Who is responsible for the space debris?', 'How much space debris is there?') and has a one-sentence caption saying what it shows. In terms of the lecture's typical infographic elements, what do the headings and captions contribute?

- A) Participation, since the viewer is asked to submit answers to the questions
- B) Text that explains key points and gives context, tying the charts into one story
- C) Feature creep, since three different chart types are used on a single poster
- D) Filtering, since each of the charts displays a different subset of the dataset

**585.** An infographic titled 'I'm Awake at 4:20am Wondering How To Move On' contains: the title; a paragraph explaining that the numbers are search interest relative to the peak value of 100; a line chart, a bar chart and a radial chart of search popularity through the day; short text notes beside the charts; and a footer reading 'Datasource: Google Trends | Viz By: ...'. Which of the lecture's typical infographic elements are present? Select all that apply.  *(select all that apply)*

- A) A title for the composition
- B) Sentences or paragraphs providing auxiliary context
- C) Additional information such as authors and sources
- D) Interactive widgets for filtering the data
- E) Numbered badges that set the reading order

**586.** A presenter has one bar chart that will be on screen for about five seconds during a talk. A colleague suggests expanding it into an infographic with several charts and explanatory paragraphs. Based on the lecture's 'when to use' guidance, what is the best response?

- A) Don't, because the viewer will not have the time to digest that story
- B) Do it, but remove the title so that there is more room for the charts
- C) Don't, because infographics are only suitable for printed media
- D) Do it, because an infographic is always clearer than a single chart

**587.** The lecture opens with a 'Sales Performance' infographic: a line chart of sales by quarter, a pie chart of sales by region, a heat map of product performance by quarter and a 'Key Insights' bullet list, all with arrows pointing to a central message, 'Strong Growth in Q4'. Which characteristics of an infographic does it show? Select all that apply.  *(select all that apply)*

- A) Multiple visualizations combined in a single composition
- B) A story on a single topic
- C) Viewer-driven filtering of the underlying data
- D) Text that states key points alongside the charts
- E) One chart type repeated as small multiples

**588.** Which statements match the lecture's advice 'Arrange pieces so they work together' for infographics? Select all that apply.  *(select all that apply)*

- A) The arrangement of pieces is important
- B) There is room to be creative in how you use your visualizations
- C) Each chart should be designed to be read only in isolation from the others
- D) Keep the infographic easy to navigate
- E) Every chart on the page should use a different colour palette


## L18 Interactivity

**589.** According to the lecture's introduction, why were visualizations in the past almost always static?

- A) Only print media was available, whereas technology now enables interactivity
- B) Designers believed that interaction distracted viewers from the data
- C) Datasets were too small for interaction to reveal anything new
- D) Interactive charts were considered less accurate than printed ones

**590.** The lecture's introduction lists things that interactivity makes possible. Which of these are on that list? Select all that apply.  *(select all that apply)*

- A) Letting the user change the angle, frame or focus of the visualization
- B) Facilitating manipulation, such as choosing which variables go on the axes
- C) Dynamic displays, such as animation, transitions and real-time updates
- D) Guaranteeing that every viewer arrives at the same interpretation
- E) Removing the need to pick an appropriate chart type for the data

**591.** A line chart shows a full dataset from 2000 to 2025. The user drags a two-handled slider to 2015 and 2020, and the chart redraws to show only those years. In the lecture's introduction, which aspect of the visualization does this interaction change?

- A) The angle, since a different chart type is now being shown
- B) The focus, since some years are now drawn with more emphasis
- C) The frame, since a different portion of the data is now in view
- D) The medium, since the chart has moved from print to screen

**592.** A dashboard lets the user pick the x-axis variable, the y-axis variable and a 'Group By' variable from three dropdowns, and a scatter plot redraws to match. In the lecture's introduction, what is this an example of?

- A) A dynamic display, because the plot is updated in real time
- B) Participation, because the user contributes data to the plot
- C) Annotation, because extra detail is shown about each point
- D) Facilitating manipulation, because the user controls what is plotted

**593.** The lecture's introduction groups several things under 'dynamic displays'. Which of these are among them? Select all that apply.  *(select all that apply)*

- A) Animation, to show change over time
- B) Transitions, for smooth updates
- C) Print export, to save the view on paper
- D) Real-time updates, to see new data as it arrives
- E) Static annotation, for fixed text labels

**594.** Which statements match the lecture's principles for using interactivity? Select all that apply.  *(select all that apply)*

- A) Not everything can, will or should be interactive
- B) A visualization shown on a screen should have at least one interactive feature
- C) Features of interactivity must be fundamentally justifiable
- D) Careless use of interactivity may obstruct a viewer's understanding
- E) Adding more interactive features reliably leads to more insight
- F) Deciding whether interactive features will help is part of the design process

**595.** The lecture contrasts 'discovery' and 'effort' when discussing interactivity. Which statement summarizes that contrast?

- A) Interactivity lets users discover insights themselves, but it requires effort from them to be rewarding
- B) Interactivity lets designers discover what users want, but it requires effort from them to implement
- C) Static charts need effort to read, while interactive charts allow discovery without any effort
- D) Discovery belongs to exploratory analysis only, and effort belongs to explanatory graphics only

**596.** A designer has one clear finding to communicate. They publish a chart in which the finding only appears after the reader picks the right options in three dropdown menus. Which points from the lecture apply to this design? Select all that apply.  *(select all that apply)*

- A) If you have a particular interpretation to impart, it is your responsibility to make it clear
- B) Do not put unnecessary effort onto your users
- C) Readers value a finding more when the controls that reveal it are hard to find
- D) Interactivity should be used with purpose, to add clarity, insight and value
- E) A digital chart needs several controls to justify being published online

**597.** Which of the following appear in the lecture's overview of interactive elements? Select all that apply.  *(select all that apply)*

- A) Slider
- B) Radio button
- C) Colour bar
- D) Mouse hover
- E) Scrollbar
- F) Axis tick label

**598.** A bar chart can aggregate sales either 'By Year' or 'By Quarter', and exactly one of the two must be active at any time. Which interactive element in the lecture's overview is illustrated with this kind of either-or choice?

- A) Checkbox
- B) Radio button
- C) Input box
- D) Scrollbar

**599.** The lecture names six kinds of interactive experience. Which one is described as 'users can include or exclude data from the display'?

- A) Filtering
- B) Navigating
- C) Highlighting
- D) Annotating

**600.** Which of the following are among the six interactive experiences named in the lecture? Select all that apply.  *(select all that apply)*

- A) Annotating
- B) Aggregating
- C) Participating
- D) Navigating
- E) Exporting
- F) Animating

**601.** How does the lecture relate filtering and highlighting to 'framing' and 'focus'?

- A) Filtering creates focus, and highlighting changes the framing
- B) Filtering changes the framing, and highlighting creates focus
- C) Both change the framing, and only annotation creates focus
- D) Both create focus, and only navigation changes the framing

**602.** Which are common interactive elements for filtering, according to the lecture? Select all that apply.  *(select all that apply)*

- A) Toggle selection of categorical items
- B) Play and pause buttons
- C) Dropdown selection of categorical items
- D) Sliders to set a range of values for a quantitative data filter
- E) Mouse-over popup dialogs

**603.** An interactive chart of the gender gap among Ph.D. graduates plots, for each country, one dot for the female percentage and one for the male percentage. It has 'Compare' checkboxes for Female, Male and All Ph.D.s. Unticking 'Male' removes the male dots from the chart. Which interactive experience is this?

- A) Highlighting, because the female dots now stand out more
- B) Filtering, because data are excluded from the display
- C) Annotating, because the checkbox reveals extra details
- D) Participating, because the user has made a selection

**604.** A chart of Nobel laureates draws every laureate as a dot, arranged by country and prize category. When the user selects 'Women', all dots stay in place, but women laureates are drawn in a saturated colour and everyone else is faded. Which interactive experience is this, in the lecture's terms?

- A) Filtering, because only one category is selected
- B) Highlighting, because emphasis is placed on selected items
- C) Annotating, because extra details are shown on demand
- D) Navigating, because the user moves to a different view

**605.** Which statements about highlighting match the lecture? Select all that apply.  *(select all that apply)*

- A) It adds visual emphasis on selected data items or values of interest
- B) It removes the non-selected data items from the display
- C) It creates focus, described as 'dialing up the volume'
- D) It can be used to highlight links across multiple panels
- E) It depends on the viewer contributing new data points

**606.** In the UK Office for National Statistics baby names chart shown in the lecture, about 100 names are drawn as faint grey lines of popularity rank over time. The user types names into a box, and those names' lines are drawn in colour with markers. Which experience and element does this combine?

- A) Highlighting through an input box
- B) Annotating through a mouse-over popup
- C) Navigating through a sequence of pages
- D) Filtering through a range slider

**607.** A news site asks readers to draw where they think the border between East and West Germany ran. After drawing, the reader sees their line together with other readers' lines and the true border, and is told they were more accurate than 96.7 percent of users. Which interactive experience does the lecture use this example for?

- A) Animating, because lines appear on the map one after another
- B) Navigating, because the viewer moves around a map of Germany
- C) Annotating, because feedback text appears after the drawing
- D) Participating, because viewers contribute data to what is shown

**608.** Which pairings of an interactive experience with one of its common interactive elements match the lecture? Select all that apply.  *(select all that apply)*

- A) Animating: play/pause buttons
- B) Participating: panning around the data
- C) Navigating: zooming in or out of a scaled level of detail
- D) Annotating: stop, reset or speed buttons
- E) Participating: submitting data through buttons, toggles or input boxes

**609.** How does the lecture describe annotative interactive experiences?

- A) They let users include or exclude subsets of the data
- B) They invite users to contribute data of their own
- C) They give users 'on demand' temporary displays of information
- D) They present the transition of temporal data over time

**610.** Which are common interactive elements for annotating, according to the lecture? Select all that apply.  *(select all that apply)*

- A) Mouse-over popup dialogs
- B) Sliders to adjust the position in time
- C) Selecting data items to reveal annotations in a separate panel
- D) Buttons or toggle controls to turn annotations on or off
- E) Panning or scrolling around the data

**611.** A matrix chart shows how often pairs of comic-book characters appeared in the same issues, with a coloured dot for each pair. When the user points at a dot, a panel beside the chart shows the two characters and the text 'appeared together 43 times'. Which interactive experience is this?

- A) Filtering, since the other pairs are excluded from the display
- B) Participating, since the user supplies the pair to be counted
- C) Navigating, since the user moves through a sequence of pages
- D) Annotating, since details about the item are shown on demand

**612.** Which statements about animated interactive experiences match the lecture? Select all that apply.  *(select all that apply)*

- A) They use temporal data to present the transition of data over time
- B) Many animations are not interactive
- C) They are defined as temporary, on-demand displays of information
- D) Sliders can be used to adjust the position in time
- E) They require the viewer to contribute data before playback starts

**613.** An animated heat map shows the height and weight distribution of NFL players for one year at a time. Under it are a PLAY button and a slider whose handle sits at 1957. What does the slider let the user do?

- A) Filter the players down to a chosen range of weights
- B) Move directly to a chosen position in time
- C) Change how fast the animation plays through the years
- D) Zoom in to a smaller region of the height axis

**614.** According to the lecture, what limitation do navigation experiences overcome, and how?

- A) Limitations of space, by letting users access multiple views or more detail
- B) Limitations of time, by letting users play through the temporal data
- C) Limitations of attention, by letting users emphasize the items they choose
- D) Limitations of colour, by letting users switch between several colour maps

**615.** Which are common interactive elements for navigating, according to the lecture? Select all that apply.  *(select all that apply)*

- A) Panning or scrolling around data
- B) Typing a name to colour one line
- C) Zooming in or out of a scaled level of detail
- D) Navigating through a sequence of panels or pages
- E) Pressing a button to add a data point

**616.** An interactive piece about the Colorado River has a sidebar listing ten sites along the river, from the Big Thompson Project to the All-American Canal. Choosing a site moves a satellite view to that location, and a small inset map shows where the view is along the river. Which interactive experience does the lecture use this example for?

- A) Navigating, because the user moves through a sequence of views
- B) Filtering, because nine of the ten sites are removed from the data
- C) Participating, because the user decides which site gets added
- D) Annotating, because a popup dialog describes the chosen site

**617.** Under 'considerations', what does the lecture say about the digital medium?

- A) Digital does not automatically imply interactive
- B) Digital visualizations should be interactive by default
- C) Digital visualizations cannot be used in infographics
- D) Digital media make static charts harder to interpret

**618.** The lecture discusses visualization type as a consideration for interactivity. Which statements match what it says? Select all that apply.  *(select all that apply)*

- A) Some visualization types are inherently more visually complex
- B) Chord diagrams and Sankey diagrams often have lines that cross each other
- C) Allowing filtering and/or highlighting may be sensible to provide clarity
- D) Bar charts and line charts should never be given interactive features
- E) Complex chart types should be animated so that their lines stop crossing

**619.** A team adds 3D rotation and animated transitions to a bar chart of four values because their plotting library makes it easy. Which of the lecture's considerations apply? Select all that apply.  *(select all that apply)*

- A) Avoid feature creep: just because you can doesn't mean you should
- B) Don't get distracted by features that are cool or fancy
- C) A digital medium implies interactivity, so viewers expect such features
- D) Use interactivity only when it enhances your visualization

**620.** Which of these are among the considerations for interactivity that close the lecture? Select all that apply.  *(select all that apply)*

- A) Medium: digital does not automatically imply interactive
- B) Visualization type: some types are inherently more visually complex
- C) Budget: interactive features should be added until funding runs out
- D) Avoid feature creep: use interactivity only when it enhances your visualization
- E) Audience size: large audiences always need more interactive controls
- F) Don't get distracted by features that are cool or fancy


## L19 Plotly Express

**621.** What is Plotly built on, according to the lecture?

- A) Matplotlib
- B) Seaborn
- C) OpenGL
- D) JavaScript

**622.** Which analogy does the lecture use to place Plotly and Plotly Express relative to the libraries used earlier in the course?

- A) Plotly is like Seaborn, and Plotly Express is like Matplotlib
- B) Plotly is like Matplotlib, and Plotly Express is like Seaborn
- C) Plotly is like pandas, and Plotly Express is like ipywidgets
- D) Plotly is like ipywidgets, and Plotly Express is like pandas

**623.** Which of these are features of Plotly Express listed in the lecture? Select all that apply.  *(select all that apply)*

- A) Close integration with pandas (and GeoPandas)
- B) Sensible, over-ridable default values
- C) Rendering through Matplotlib axes objects
- D) Automatic hover mouse-over labels
- E) Exportation to JavaScript/HTML
- F) Interactivity only once Dash is installed

**624.** What does the lecture mean by calling Plotly Express a 'high-level API'?

- A) It needs fewer rows of data than Matplotlib to draw the same kind of plot
- B) It gives direct control over every individual JavaScript element of a figure
- C) It runs on a remote server, so that no local installation is ever needed
- D) It can create nearly all the standard visualization types with one line of code

**625.** How is Plotly Express conventionally imported, as done in the lecture notebook?

- A) import plotly as px
- B) import plotly.pyplot as px
- C) from plotly import express as plt
- D) import plotly.express as px

**626.** Assume px is plotly.express. A Seaborn scatter plot is made with the call shown. Based on the argument correspondences given in the lecture, which Plotly Express call is its equivalent?

```python
sns.scatterplot(x='views', y='likes', data=df, hue='channel_title')
```

- A) px.scatter(x='views', y='likes', data=df, hue='channel_title')
- B) px.scatter(x='views', y='likes', data_frame=df, color='channel_title')
- C) px.scatter(x='views', y='likes', frame=df, colour='channel_title')
- D) px.scatterplot(x='views', y='likes', data_frame=df, color='channel_title')

**627.** Assume px is plotly.express. Which Plotly Express function does the lecture list for making a radar plot?

- A) px.radar()
- B) px.bar_polar()
- C) px.line_polar()
- D) px.sunburst()

**628.** Assume px is plotly.express. Which function-to-plot pairings match the lecture's list of Plotly Express plot types? Select all that apply.  *(select all that apply)*

- A) px.imshow() for heat maps
- B) px.heatmap() for heat maps
- C) px.bar_polar() for circular bar plots
- D) px.density_contour() for contour plots
- E) px.hierarchy() for treemaps
- F) px.choropleth() for choropleth maps

**629.** Assume px is plotly.express. df holds trending videos from five YouTube channels. Compared with the same call without the last two arguments, what do color= and symbol= add here?

```python
px.scatter(x='views', y='likes', data_frame=df,
           color='channel_title', symbol='channel_title')
```

- A) Each channel gets its own subplot, arranged in a row of five panels
- B) Each point is labelled permanently with its channel name beside the marker
- C) Each channel gets its own colour and marker symbol, and a legend is added
- D) Each channel is filtered in turn, with a dropdown to switch between them

**630.** A Plotly Express scatter plot is created with color='channel_title' and no other customization. Which interactive features does the lecture point out in this plot? Select all that apply.  *(select all that apply)*

- A) Hovering over a point displays its values and the channel it belongs to
- B) Clicking a channel in the legend turns that channel on or off
- C) Double-clicking a point lets the viewer edit its value in the DataFrame
- D) The viewer can pan around the plot and zoom in or out
- E) A dropdown menu appears for choosing a different x-axis column

**631.** Assume px is plotly.express. What do range_x and range_y do in this call?

```python
px.scatter(x='views', y='likes', data_frame=df,
           range_x=[0, 10e6], range_y=[0, 5e6])
```

- A) They drop the rows of df whose views or likes fall outside the given values
- B) They add range sliders under the plot for the viewer to drag
- C) They set the tick spacing: every 10 units on x and every 5 units on y
- D) They set the axis limits: x from 0 to 10 million, y from 0 to 5 million

**632.** In a Plotly Express scatter plot of YouTube videos, you want each hover popup to be headed by the video's title, taken from the 'title' column of the DataFrame. Which argument does this?

- A) title='title'
- B) legend='title'
- C) hover_name='title'
- D) hover_data='title'

**633.** Assume px is plotly.express. Which statements about the hover popups produced by this call are correct? Select all that apply.  *(select all that apply)*

```python
px.scatter(x='views', y='likes', data_frame=df,
           color='channel_title',
           hover_name='title',
           hover_data=['comment_count'])
```

- A) The popup is headed by the video's title
- B) The popup still shows the views and likes values
- C) The popup shows only comment_count, and nothing else
- D) The popup also shows the comment count
- E) The markers are sized according to comment_count

**634.** Assume px is plotly.express. What does the hover popup for a point contain when the plot is made with this call?

```python
px.scatter(x='views', y='likes', data_frame=df,
           color='channel_title', symbol='channel_title',
           hover_name='title',
           hover_data={'likes': False,
                       'views': False,
                       'channel_title': False,
                       'comment_count': True})
```

- A) Every column of df, apart from the comment count
- B) The likes, views and channel title, but no comment count
- C) The video title and the comment count only
- D) Nothing at all, because hover popups are switched off

**635.** Assume px is plotly.express. df holds trending YouTube videos with a trending_month column. Which statements about this call are correct? Select all that apply.  *(select all that apply)*

```python
px.histogram(x='views', data_frame=df, histnorm='probability',
             range_x=(0, 5e6), range_y=(0, 1),
             animation_frame='trending_month')
```

- A) It creates an interactive animation across the trending_month variable
- B) Each frame of the animation is the histogram for one trending month
- C) It draws the monthly histograms side by side as small multiples
- D) range_x and range_y give every frame the same axis limits
- E) It only animates once a Dash callback has been written for it

**636.** Assume px is plotly.express. In this call, why is range_y=(0, 1) a sensible choice together with histnorm='probability'?

```python
px.histogram(x='views', data_frame=df, histnorm='probability',
             range_x=(0, 5e6), range_y=(0, 1),
             animation_frame='trending_month')
```

- A) The y-axis is on a log scale, which Plotly always labels from 0 up to 1
- B) The bar heights are raw counts, and 1 is the default count given to each bin
- C) The bar heights are fractions of the observations, so they lie between 0 and 1
- D) The views column is rescaled to lie between 0 and 1 before it is binned

**637.** Assume px is plotly.express. What does a Plotly Express function such as px.scatter() return?

- A) A Plotly Figure object, with methods such as show() and write_html()
- B) A pandas DataFrame holding the coordinates that were plotted
- C) A Matplotlib Axes object, as Seaborn's plotting functions do
- D) An HTML string that has to be written to a file by hand

**638.** Assume px is plotly.express. fig is a Plotly figure returned by px.scatter(). Which line saves it as a standalone file that keeps its interactive features and can be opened in a browser?

- A) fig.savefig('scatter.html')
- B) fig.write_html('scatter.html')
- C) fig.write_image('scatter.html')
- D) px.export(fig, 'scatter.html')

**639.** A figure is exported with fig.write_html('scatter.html'). According to the lecture, which statements about the exported visualization are correct? Select all that apply.  *(select all that apply)*

- A) It does not need Python or a Jupyter notebook to be viewed
- B) It includes the data represented and the visual style
- C) It is a static picture, so hover labels and zooming are lost
- D) It can be embedded in HTML and put online on a website
- E) It can only be produced once the kaleido package is installed

**640.** Which statements about exporting a Plotly figure to a static image match the lecture? Select all that apply.  *(select all that apply)*

- A) It requires the kaleido Python package to be installed
- B) It is done with fig.write_image(), for example fig.write_image('test.pdf')
- C) It is done with fig.write_html() by giving a .png file name
- D) Static formats mentioned in the lecture include png and pdf
- E) The saved image keeps the hover labels and legend toggling

**641.** Assume px is plotly.express. This code is meant to display a Plotly Express figure and then save it as a PNG. Which statement about it is correct?

```python
fig = px.scatter(x='views', y='likes', data_frame=df)
fig.show()
fig.savefig('scatter.png')
```

- A) Line 1 fails, because px.scatter() does not return anything to assign
- B) Line 2 fails, because Plotly figures are shown with plt.show() instead
- C) All three lines run, and the PNG that is saved keeps its hover labels
- D) Line 3 fails, because Plotly figures are saved with write_image(), not savefig()

**642.** You have built an interactive Plotly Express scatter plot in a notebook. A colleague without Python wants to explore it, hovering over points and zooming. Based on the lecture, what should you send?

- A) A PDF made with fig.write_image(), since PDF files keep the hover labels
- B) An HTML file made with fig.write_html(), to be opened in a browser
- C) The notebook file, since Plotly figures only run inside Jupyter
- D) A PNG made with plt.savefig(), since PNG files can be zoomed

**643.** Assume px is plotly.express. df has one row per games console, with its Company, Platform and Units sold. Which statements about the chart made by this call are correct? Select all that apply.  *(select all that apply)*

```python
px.sunburst(data_frame=df, path=['Company', 'Platform'],
            values='Units sold', height=600, width=600)
```

- A) It is a hierarchical pie chart
- B) Company is the inner level and Platform is the level outside it
- C) Segment sizes are based on the Units sold column
- D) The order of the names in path= has no effect on the chart
- E) Platform is the inner level and Company is the level outside it

**644.** Assume px is plotly.express. The sunburst call shown is to be turned into a treemap with the same hierarchy. According to the lecture, what needs to change?

```python
px.sunburst(data_frame=df, path=['Company', 'Platform'],
            values='Units sold', height=600, width=600)
```

- A) Pivot df into a 2D grid first, because px.treemap needs data in display layout
- B) Replace path= with x= and y=, because treemaps are drawn on rectangular axes
- C) Replace px.sunburst with px.treemap and keep path= and values= as they are
- D) Add line_close=True, because the rectangles of a treemap must be closed

**645.** Assume px is plotly.express. You have console sales with a Company column and a Platform column, and want one figure that shows platforms nested inside companies. Which Plotly Express functions shown in the lecture take a path= argument for such a hierarchy? Select all that apply.  *(select all that apply)*

- A) px.sunburst()
- B) px.bar_polar()
- C) px.treemap()
- D) px.line_polar()
- E) px.density_heatmap()

**646.** Assume px is plotly.express. df_sports holds the number of videos (video_id) that two channels published on each day of the week. What does line_close=True do in this call?

```python
px.line_polar(r='video_id', theta='publish_dayname', data_frame=df_sports,
              color='channel_title', line_close=True)
```

- A) It fills the area enclosed by each channel's line with a solid colour
- B) It removes the gap between the bars of neighbouring weekdays
- C) It stops the viewer from zooming or panning on the polar plot
- D) It joins the last point back to the first, closing the radar plot's loop

**647.** Assume px is plotly.express. df_sports holds the number of videos (video_id) that two channels published on each day of the week. Which statements about this call are correct? Select all that apply.  *(select all that apply)*

```python
px.line_polar(r='video_id', theta='publish_dayname', data_frame=df_sports,
              color='channel_title', line_close=True)
```

- A) theta= places the day names around the circle
- B) r= gives the number of videos as the distance from the centre
- C) color= draws a separate line for each channel
- D) x= and y= must also be given for the plot to be drawn
- E) It produces a circular bar plot

**648.** Assume px is plotly.express. df has one row per diamond. What does each cell of this heat map show?

```python
px.density_heatmap(x='clarity', y='colour', z='carat',
                   data_frame=df, histfunc='avg')
```

- A) The number of diamonds with that clarity and colour
- B) The total carat of diamonds with that clarity and colour
- C) The largest carat among diamonds with that clarity and colour
- D) The average carat of diamonds with that clarity and colour

**649.** Assume px is plotly.express. Why is the pivot() step needed before px.imshow() in this code?

```python
df_hm = df[['colour', 'clarity', 'carat']].groupby(['colour', 'clarity']).mean().reset_index()
df_hm = df_hm.pivot(index='colour', columns='clarity', values='carat')
px.imshow(df_hm)
```

- A) px.imshow() displays a 2D grid, so the data must be arranged like the heat map
- B) px.imshow() only accepts columns whose names are valid colour names
- C) px.imshow() cannot read a DataFrame that still has its default integer index
- D) px.imshow() needs the carat values rescaled so that they lie between 0 and 1

**650.** Assume px is plotly.express. What is the purpose of the second line in this code?

```python
df_hm = df_hm.pivot(index='colour', columns='clarity', values='carat')
df_hm = df_hm[['SI2', 'SI1', 'VS2', 'VS1', 'VVS2', 'VVS1', 'IF']]
px.imshow(df_hm)
```

- A) It removes clarity grades that have too few diamonds to average
- B) It puts the clarity columns into a meaningful order for the x-axis
- C) It converts the clarity columns from text into numeric values
- D) It renames the clarity columns to shorter labels for the axis

**651.** Assume px is plotly.express. Which statements about the two ways of making heat maps shown in the lecture, px.density_heatmap() and px.imshow(), are correct? Select all that apply.  *(select all that apply)*

- A) px.density_heatmap() can take x, y and z column names and aggregate with histfunc
- B) px.imshow() treats its input as a 2D pixel display
- C) px.imshow() can also display rasterized images
- D) px.density_heatmap() needs the data pivoted into a grid beforehand
- E) px.imshow() aggregates a long-format DataFrame by itself

**652.** Which statements about pandas plotting match the lecture? Select all that apply.  *(select all that apply)*

```python
pd.set_option('plotting.backend', 'plotly')
df.plot(kind='scatter', x='Height', y='Weight')
```

- A) By default, the pandas .plot() method uses Matplotlib
- B) After the first line, the second line produces a Plotly figure
- C) The option has to be set again for every DataFrame that is plotted
- D) The course skipped pandas plotting because Seaborn gives a much better experience for Matplotlib-based plots
- E) After the first line, .plot() only works if px is called on its result

**653.** The lecture shows a map of Python visualization libraries grouped around hubs such as Matplotlib, JavaScript, d3js and OpenGL, with the handwritten notes 'so far this was our focus' and 'now we will discuss this'. Which statement about that diagram is correct?

- A) seaborn and plotly both hang off the Matplotlib hub, next to pandas
- B) seaborn hangs off the d3js hub, and plotly hangs off the OpenGL hub
- C) seaborn hangs off the Matplotlib hub, and plotly hangs off the JavaScript hub
- D) seaborn hangs off the JavaScript hub, and plotly hangs off the d3js hub

**654.** According to the lecture's summary, why can interactive Plotly Express plots be exported and embedded in websites?

- A) Because they are implemented in JavaScript, which web browsers run
- B) Because they are saved as Matplotlib figures that browsers can render
- C) Because each viewer's browser starts a Python kernel to redraw them
- D) Because they are converted into animated GIF images when exported

**655.** Which plot types does the lecture single out as difficult to make with Matplotlib but easy with Plotly Express? Select all that apply.  *(select all that apply)*

- A) Sunburst charts
- B) Scatter plots
- C) Treemaps
- D) Histograms
- E) Line plots

**656.** How does the lecture describe a sunburst chart?

- A) A heat map drawn on polar axes
- B) A circular bar plot of counts
- C) A radar plot with a closed loop
- D) A hierarchical pie chart

**657.** Which requirement is the strongest reason, based on the lecture, to build a chart with Plotly Express instead of Seaborn?

- A) Viewers should hover, zoom and toggle groups in a web browser
- B) The chart must take its data from named DataFrame columns
- C) The chart must be a static image placed in a printed report
- D) The chart must be created with a single line of plotting code

**658.** The Plotly Express features shown in the lecture can be matched to the interactive experiences from the interactivity lecture. Which pairings are correct? Select all that apply.  *(select all that apply)*

- A) Hover popups showing a point's values: annotating
- B) Clicking a legend entry to turn a channel off: filtering
- C) Panning and zooming the plot: navigating
- D) Playing through the values of animation_frame: participating
- E) Panning and zooming the plot: animating

**659.** Which statements match the lecture's summary of Plotly Express? Select all that apply.  *(select all that apply)*

- A) It is a high-level API to Plotly
- B) It can create interactive plots for nearly all the standard visualization types in the course
- C) It is built on top of Matplotlib, as Seaborn is
- D) Its interactive plots can be exported and embedded in websites
- E) Its plots become interactive only when they are served by Dash

**660.** The lecture lists 'sensible, over-ridable default values' as a feature of Plotly Express. Which step from the notebook is an example of overriding a default?

- A) Importing the library under the short name px
- B) Reading the CSV file with the parse_dates= option
- C) Assigning the returned figure to a variable called fig
- D) Passing hover_data= to change what the hover popup shows


## L20 Plotly Dash

**661.** Which statements about Dash match the lecture? Select all that apply.  *(select all that apply)*

- A) It is a library for creating Plotly dashboards
- B) It combines Plotly visualizations with HTML elements
- C) It requires the callback functions to be written in JavaScript
- D) It provides a way to create web-based dashboards in Python
- E) It is a tool for exporting Plotly figures as static images

**662.** According to the lecture, a basic Dash dashboard has three components. Which are they? Select all that apply.  *(select all that apply)*

- A) The Dash object, which is the dashboard
- B) A Matplotlib canvas that renders each graph
- C) The layout, which contains the components of the dashboard
- D) The callback function, which connects widgets to the visualizations
- E) An export step that writes each graph to an HTML file

**663.** Which import line for Dash matches the lecture notebook?

- A) from dash import Dash, html, dcc, callback, Output, Input
- B) from plotly import Dash, html, dcc, callback
- C) import dash.express as dx
- D) from dash.widgets import Dropdown, Graph, Output, Input

**664.** Assume Dash, html, dcc, callback, Output and Input are imported from dash. In the lecture's step-by-step dashboard, what does this line create?

```python
app = Dash(__name__)
```

- A) The callback that links the widgets to the graph
- B) The layout that holds the dashboard's components
- C) The Plotly figure that the dashboard will display
- D) The Dash object, which is the dashboard itself

**665.** According to the lecture, what does the layout of a Dash dashboard contain?

- A) Only Plotly figures, one for each row of the page
- B) Only JavaScript snippets exported from Plotly Express
- C) A mix of html components and dcc widgets
- D) Matplotlib axes wrapped in ipywidgets containers

**666.** What does 'dcc' refer to in Dash?

- A) Dash core components, which is what Dash calls its widgets
- B) Dash callback controller, the module that runs the callbacks
- C) Dash CSS classes, the styles that position the widgets
- D) Dash chart collection, the built-in set of plot types

**667.** Assume Dash, html, dcc, callback, Output and Input are imported from dash. What does this component produce in the dashboard?

```python
html.H1(children='Hello Dash', style={'textAlign': 'center'})
```

- A) A text input box that is pre-filled with 'Hello Dash'
- B) A graph whose title is 'Hello Dash', placed in the centre
- C) A level 1 header reading 'Hello Dash', centred using a CSS style
- D) A dropdown with one option, 'Hello Dash', in the middle

**668.** Assume Dash, html, dcc, callback, Output and Input are imported from dash. What does value='comment_count' do in this dropdown?

```python
dcc.Dropdown(['views', 'likes', 'comment_count'],
             value='comment_count', id='dropdown-selection')
```

- A) It makes comment_count the option that is selected to begin with
- B) It removes comment_count from the list of available options
- C) It makes comment_count the label shown above the dropdown
- D) It makes comment_count the only option the callback accepts

**669.** Assume Dash, html, dcc, callback, Output and Input are imported from dash and px is plotly.express. When the callback in this dashboard runs, what is passed in as yaxis?

```python
app.layout = html.Div([
    dcc.Dropdown(['views', 'likes', 'comment_count'],
                 value='comment_count', id='dropdown-selection'),
    dcc.Graph(id='graph-content')
])

@callback(
    Output('graph-content', 'figure'),
    Input('dropdown-selection', 'value')
)
def update_graph(yaxis):
    df_tmp = df[['trending_date', yaxis]].groupby('trending_date').mean().reset_index()
    return px.line(df_tmp, x='trending_date', y=yaxis)
```

- A) The id string 'dropdown-selection'
- B) The figure currently shown in the dcc.Graph
- C) The currently selected value of the dropdown
- D) The full list of options in the dropdown

**670.** Assume Dash, html, dcc, callback, Output and Input are imported from dash and px is plotly.express. The layout contains a dcc.Dropdown with id 'dropdown-selection' and a dcc.Graph with id 'graph-content'. What happens to the line plot that update_graph returns?

```python
@callback(
    Output('graph-content', 'figure'),
    Input('dropdown-selection', 'value')
)
def update_graph(yaxis):
    df_tmp = df[['trending_date', yaxis]].groupby('trending_date').mean().reset_index()
    return px.line(df_tmp, x='trending_date', y=yaxis)
```

- A) It is written to an HTML file on disk that is given the name graph-content
- B) It is passed back into the function as the next value of the yaxis argument
- C) It becomes the 'figure' field of the component whose id is 'graph-content'
- D) It replaces the 'value' field of the dropdown, so the menu shows a figure

**671.** Assume Dash, html, dcc, callback, Output and Input are imported from dash and px is plotly.express. The layout contains a dcc.Dropdown with id 'dropdown-selection' and a dcc.Graph with id 'graph-content'. While the dashboard is in use, when is update_graph called?

```python
@callback(
    Output('graph-content', 'figure'),
    Input('dropdown-selection', 'value')
)
def update_graph(yaxis):
    df_tmp = df[['trending_date', yaxis]].groupby('trending_date').mean().reset_index()
    return px.line(df_tmp, x='trending_date', y=yaxis)
```

- A) Whenever the DataFrame df is modified elsewhere in the script
- B) Only once, at the moment the Python script is first imported
- C) Every time the user hovers the mouse over the graph
- D) When the user selects an item in the dropdown, changing its value

**672.** Assume Dash, html, dcc, callback, Output and Input are imported from dash and px is plotly.express. This callback drives a dashboard built on a table of trending YouTube videos. If the user picks 'likes' in the dropdown, what does the graph show?

```python
@callback(
    Output('graph-content', 'figure'),
    Input('dropdown-selection', 'value')
)
def update_graph(yaxis):
    df_tmp = df[['trending_date', yaxis]].groupby('trending_date').mean().reset_index()
    return px.line(df_tmp, x='trending_date', y=yaxis)
```

- A) A line of the total likes for each channel
- B) A scatter of likes against views for each video
- C) A line of the average likes for each trending date
- D) A line of the number of videos for each trending date

**673.** In the lecture's dashboard, the dropdown has id='dropdown-selection' and the graph has id='graph-content'. What does the lecture say about these ids?

- A) They are fixed names that Dash reserves for the first dropdown and graph
- B) They must match the names of columns in the DataFrame being plotted
- C) They must match the name of the callback function and its argument
- D) They are just names we choose, like variable names, which the callback uses

**674.** Assume Dash, html, dcc, callback, Output and Input are imported from dash and px is plotly.express. The graph in this dashboard never updates when the dropdown is changed. What is wrong?

```python
app.layout = html.Div([
    dcc.Dropdown(['views', 'likes'], value='views', id='dropdown-selection'),
    dcc.Graph(id='graph-content')
])

@callback(
    Output('graph', 'figure'),
    Input('dropdown-selection', 'value')
)
def update_graph(yaxis):
    df_tmp = df[['trending_date', yaxis]].groupby('trending_date').mean().reset_index()
    return px.line(df_tmp, x='trending_date', y=yaxis)
```

- A) The Input should reference the 'figure' field of the dropdown, not 'value'
- B) The dropdown options should be given as a dictionary rather than as a list
- C) The function should be named update_figure so that Dash is able to find it
- D) The Output id 'graph' does not match the dcc.Graph's id, 'graph-content'

**675.** Which statements about Input() and Output() in a Dash callback decorator match the lecture? Select all that apply.  *(select all that apply)*

- A) Each one references the id of a component in the layout
- B) Each one references a specific field of that component, such as 'value' or 'children'
- C) For an Input, the data in that field is passed as an argument of the callback function
- D) For an Output, that field is set from what the callback function returns
- E) The id given must start with the type of the component, such as 'graph-'

**676.** Assume Dash, html, dcc, callback, Output and Input are imported from dash and px is plotly.express. The layout has an html.H1 with id 'dashboard-title', a dcc.Dropdown with id 'dropdown-selection', a dcc.Input text box with id 'text-input' and a dcc.Graph with id 'graph-content'. Which statements about this callback are correct? Select all that apply.  *(select all that apply)*

```python
@callback(
    Output('dashboard-title', 'children'),
    Output('graph-content', 'figure'),
    Input('dropdown-selection', 'value'),
    Input('text-input', 'value')
)
def update_graph(yaxis, title):
    df_tmp = df[['trending_date', yaxis]].groupby('trending_date').mean().reset_index()
    return title, px.line(df_tmp, x='trending_date', y=yaxis)
```

- A) yaxis receives the value selected in the dropdown
- B) title receives the text typed into the text box
- C) The first returned item becomes the text shown by the H1 header
- D) The function only runs when both widgets change at the same moment
- E) The returned line plot is assigned to the dropdown's value

**677.** Assume Dash, html, dcc, callback, Output and Input are imported from dash and px is plotly.express. 'dashboard-title' is an html.H1 and 'graph-content' is a dcc.Graph. What is wrong with this callback?

```python
@callback(
    Output('dashboard-title', 'children'),
    Output('graph-content', 'figure'),
    Input('dropdown-selection', 'value'),
    Input('text-input', 'value')
)
def update_graph(yaxis, title):
    df_tmp = df[['trending_date', yaxis]].groupby('trending_date').mean().reset_index()
    fig = px.line(df_tmp, x='trending_date', y=yaxis)
    return fig, title
```

- A) A callback may have several Inputs but only a single Output
- B) The returned values are in the wrong order for the two Outputs
- C) The two Inputs may not both reference a field called 'value'
- D) The function arguments must have the same names as the widget ids

**678.** In the lecture's dashboard, a callback Output is declared as Output('dashboard-title', 'children'), where 'dashboard-title' is the id of an html.H1. What does setting the 'children' field change?

- A) The CSS style applied to the header
- B) The id that other callbacks refer to
- C) The widgets placed below the header
- D) The content that the header displays

**679.** A dashboard has a dropdown that controls a graph through a callback. You add a dcc.Input text box to app.layout so that the user can change the text of the html.H1 header. Following the lecture's 'Multiple Widgets' example, what else must change?

- A) Add an Input() for the text box with a matching function argument, plus an Output() for the header
- B) Create a second Dash object with its own layout, since each app supports only one widget
- C) Give the text box the same id as the dropdown, so that both feed one function argument
- D) Nothing: Dash links any new widget in the layout to the nearest header automatically

**680.** Which pairings of a widget with its Dash core component match the lecture? Select all that apply.  *(select all that apply)*

- A) Dropdown menus: dcc.Dropdown()
- B) Checkboxes: dcc.Checkbox()
- C) Range sliders: dcc.RangeSlider()
- D) Text input boxes: dcc.Input()
- E) Text input boxes: dcc.TextBox()
- F) Checkboxes: dcc.Checklist()

**681.** A dashboard should let the user pick a start month and an end month with one control that has two handles. Which Dash core component from the lecture's list fits?

- A) dcc.Checklist()
- B) dcc.Slider()
- C) dcc.RangeSlider()
- D) dcc.Input()

**682.** The lecture imports Dash, html, dcc, callback, Output and Input from dash. Which of these component references are used in the lecture's dashboards? Select all that apply.  *(select all that apply)*

- A) html.Div
- B) dcc.Graph
- C) html.Dropdown
- D) html.H1
- E) dcc.Div
- F) dcc.Input

**683.** Which statements about dcc.Dropdown() properties match the lecture? Select all that apply.  *(select all that apply)*

- A) multi=True allows multiple selections from the list of options
- B) clearable=True adds a small x to clear a selection from the menu
- C) searchable=True enables searching in the list of options
- D) multi=True draws several separate dropdown menus side by side
- E) style= takes the path of a CSS file to load for the widget

**684.** Assume Dash, html, dcc, callback, Output and Input are imported from dash. In this dropdown, what are the month names used for?

```python
dcc.Dropdown({1: 'January', 2: 'February', 3: 'March'},
             value='1', id='month-selection')
```

- A) They are the values passed to the callback when a month is selected
- B) They are the labels shown to the user, while the keys are the values
- C) They are the ids used by Input() to refer to each of the options
- D) They are tooltips shown when the user hovers over the dropdown

**685.** Assume Dash, html, dcc, callback, Output and Input are imported from dash and px is plotly.express. month is the value of the dropdown described in the comment. Why does the function check isinstance(month, list)?

```python
# In the layout:
# dcc.Dropdown({1: 'January', 2: 'February', ...}, value='1',
#              id='month-selection', multi=True, clearable=False)
def update_graph(month):
    df_tmp = df[df.channel_title.isin(top4_channels)].copy()
    if isinstance(month, list):
        df_tmp['sizes'] = df_tmp.trending_month.apply(lambda x: 2 if str(x) in month else 0.25)
    else:
        df_tmp['sizes'] = df_tmp.trending_month.apply(lambda x: 2 if str(x) == month else 0.25)
    return px.scatter(df_tmp, x='likes', y='comment_count',
                      color='channel_title', size='sizes')
```

- A) Dash passes every Input to a callback as a list of one element by default
- B) With clearable=False the value is wrapped in a list to stop it from being removed
- C) With multi=True the value can be a list of selected months rather than a single one
- D) The DataFrame column trending_month holds a list of months for each video

**686.** Assume Dash, html, dcc, callback, Output and Input are imported from dash and px is plotly.express. The user selects March and April in the dropdown described in the comment. In terms of the interactive experiences from the interactivity lecture, what does this dashboard do?

```python
# In the layout:
# dcc.Dropdown({1: 'January', 2: 'February', ...}, value='1',
#              id='month-selection', multi=True, clearable=False)
def update_graph(month):
    df_tmp = df[df.channel_title.isin(top4_channels)].copy()
    if isinstance(month, list):
        df_tmp['sizes'] = df_tmp.trending_month.apply(lambda x: 2 if str(x) in month else 0.25)
    else:
        df_tmp['sizes'] = df_tmp.trending_month.apply(lambda x: 2 if str(x) == month else 0.25)
    return px.scatter(df_tmp, x='likes', y='comment_count',
                      color='channel_title', size='sizes')
```

- A) Highlighting: videos from the selected months are drawn larger than the rest
- B) Filtering: videos from the other months are removed from the scatter plot
- C) Animating: the scatter plot plays through the selected months in sequence
- D) Participating: the user contributes new data points to the scatter plot

**687.** Which statements about arranging components in a Dash dashboard match the lecture? Select all that apply.  *(select all that apply)*

- A) By default, Dash positions components in vertical order, similar to ipywidgets
- B) In an HTML table, html.Tr is a row and html.Td is an individual cell
- C) Widths can be set by passing CSS values in a style dictionary
- D) A dcc.Graph cannot be placed inside a table cell
- E) app.layout takes a grid= argument that sets the rows and columns

**688.** Assume Dash, html, dcc, callback, Output and Input are imported from dash. What does this piece of a Dash layout describe?

```python
html.Td(dcc.Dropdown(['views', 'likes', 'comment_count'],
                     value='views', id='dropdown-selection'),
        style={'width': '50%'})
```

- A) A table row whose height is half of the page
- B) A dropdown in which half of the options are hidden
- C) A table cell, half the table's width, holding a dropdown
- D) A header that is centred across half of the page

**689.** In the lecture's examples, which line starts the dashboard so that it can be viewed?

- A) app.show()
- B) app.run(debug=True)
- C) app.layout.render()
- D) Dash.display(app)

**690.** According to the lecture, what do you do to run a Dash dashboard outside of a Jupyter notebook? Select all that apply.  *(select all that apply)*

- A) Copy the code that creates the dashboard into a Python script, for example app.py
- B) Execute the script, for example with python app.py
- C) Open a browser and go to the address that is printed, such as http://127.0.0.1:8050/
- D) Call fig.write_html() on every graph and open each of the files
- E) Include the import statements and the data reading in the script
- F) Install kaleido so that the dashboard can be converted to a PDF

**691.** You want a web page where the user chooses a column from a dropdown, and Python code then recomputes daily averages and redraws a Plotly line chart. Which approach from the lectures provides this?

- A) A figure exported once as a static image with fig.write_image()
- B) A Dash app with a dcc.Dropdown, a dcc.Graph and a callback
- C) A scatter plot with hover_data= set to the chosen column name
- D) A pandas plot made with the plotting backend set to plotly

**692.** Which statements match the lecture's summary of Dash? Select all that apply.  *(select all that apply)*

- A) It is a way to build a visualization dashboard from Plotly visualizations
- B) Getting its full power requires familiarity with HTML and CSS
- C) Its dashboards can only be displayed inside a Jupyter notebook
- D) It is good for web-based dashboards
- E) It replaces Plotly Express with a plotting API of its own

**693.** In a Dash dashboard, what is the role of the callback function?

- A) It defines the order in which components appear on the page
- B) It exports the finished dashboard to an HTML file
- C) It loads the data file when the script is started
- D) It connects the widgets to the visualizations

**694.** A Dash dashboard has a dropdown and a graph linked by one callback. Which sequence describes what happens when the user picks a new dropdown item?

- A) The graph's figure is sent to the dropdown, which then redraws its list of options
- B) The whole script is run again from the top, which rebuilds the layout with the new value
- C) The callback is called with the dropdown's value, and its return value sets the graph's figure
- D) The browser edits the figure directly, and the Python function is informed afterwards

**695.** What is the role of dcc.Graph(id='graph-content') in the lecture's dashboards?

- A) It is the function that creates the line plot from the trending-videos DataFrame
- B) It is the component that displays a Plotly figure, supplied through its 'figure' field
- C) It is the container that stacks all of the other components in vertical order
- D) It is the decorator that registers the update_graph function as a callback

**696.** In a Dash layout, how do html and dcc differ in what they provide?

- A) html provides HTML elements such as headers, divs and tables, and dcc provides widgets and graphs
- B) html provides the Plotly plots themselves, and dcc provides the CSS styles applied to them
- C) html provides the callback decorators, and dcc provides the connections to the data files
- D) html provides static images of each figure, and dcc provides animated versions of them

**697.** A Plotly figure saved with fig.write_html() and a Dash dashboard can both be viewed in a browser. Based on the two lectures, what is a key difference between them?

- A) The HTML file loses its hover labels and zooming, while the Dash app keeps all of the figure's built-in interactivity
- B) The HTML file is a standalone figure needing no Python, while the Dash app runs Python callbacks when widgets change
- C) The HTML file can only be opened from inside Jupyter, while the Dash app can be opened by double-clicking a file
- D) The HTML file is redrawn by Matplotlib in the browser, while the Dash app is redrawn by Seaborn on a server

**698.** According to the lecture, why can dashboards built with Dash be used on the web, outside Python notebooks?

- A) Because Dash converts each figure into a Matplotlib image file
- B) Because Plotly runs on JavaScript, which web browsers execute
- C) Because Dash requires every viewer to have Jupyter installed
- D) Because Plotly stores each figure as a page of a PDF document

**699.** Consider the pieces of the lecture's basic dashboard. Which descriptions of what each piece does are correct? Select all that apply.  *(select all that apply)*

- A) app = Dash(__name__) creates the dashboard object
- B) app.layout holds the components that are shown on the page
- C) @callback with Input and Output links a widget's field to a function, and the function's result to another field
- D) app.run(debug=True) writes the dashboard to a PDF file
- E) dcc.Graph reads the CSV file into a DataFrame

**700.** A Dash layout contains a dcc.Dropdown and a dcc.Graph, but no callback has been written. What is the consequence?

- A) Dash writes a default callback that plots whichever option is selected
- B) The dropdown stays hidden until a callback refers to it by its id
- C) The dashboard cannot start, because every component needs a callback
- D) The widgets appear, but selecting a dropdown item does not change the graph


## L21 ipywidgets

**701.** According to the Lecture 21 notebooks, what is ipywidgets?

- A) A Matplotlib backend that adds panning and zooming inside a figure
- B) A tool that turns a Jupyter notebook into a standalone web application
- C) A library for adding interactive elements within a Jupyter notebook
- D) A JavaScript-based package for drawing interactive map tile layers

**702.** What control does this call display in the notebook?

```python
def f(x):
    return x

widgets.interact(f, x=10);
```

- A) A slider of floating point values
- B) A slider of integer values
- C) A text box containing the number 10
- D) A drop-down menu with the single item 10

**703.** The slider below is created from a single integer. What range does it cover by default?

```python
def f(x):
    return x

widgets.interact(f, x=10);
```

- A) 0 to 10
- B) 0 to 100
- C) -10 to 10
- D) -10 to 30

**704.** Select all that apply. Which statements about the argument passed for x in calls like the one below are correct for the abbreviated form of interact?  *(select all that apply)*

```python
widgets.interact(f, x=(10, 100, 5));
```

- A) A tuple (min, max) sets the range of the slider
- B) A list [min, max] also creates a slider over that range
- C) A triple (min, max, step) also sets the increment between values
- D) A single positive number x gives a default range of [-x, 3x]
- E) A boolean creates a slider with two positions, off and on

**705.** Select all that apply. Which pairings of an abbreviated interact argument and the widget it creates are correct?  *(select all that apply)*

- A) x=True creates a checkbox
- B) x=10.0 creates a numeric text box with a spin box
- C) x='Hello Widget' creates an input text box
- D) x={'Orange': 1, 'Red': 4} creates a set of radio buttons
- E) x=['apple', 'orange', 'banana'] creates a drop-down menu

**706.** The user chooses Green in the control created below. What is passed to f?

```python
def f(x):
    return x

widgets.interact(f, x={'Orange': 1, 'Yellow': 2, 'Green': 3, 'Red': 4});
```

- A) The integer 3
- B) The string 'Green'
- C) The tuple ('Green', 3)
- D) The integer 2, its zero-based position

**707.** Which controls does this decorated function get?

```python
@widgets.interact(x=True, y=(0, 50.0, 0.1))
def g(x, y):
    return y if x else y / 10.0
```

- A) A text box for x and an integer slider for y
- B) A checkbox for x and a drop-down of three numbers for y
- C) A checkbox for x and a floating point slider for y
- D) A toggle button for x and a two-handled range slider for y

**708.** What is the effect of widgets.fixed(20) in this code?

```python
@widgets.interact(x=True, y=widgets.fixed(20))
def g(x, y):
    return y if x else y / 10.0
```

- A) A slider for y is shown but it is locked at the value 20
- B) No widget is created for y, and 20 is always passed to g
- C) A slider for y is created whose maximum is fixed at 20
- D) A text box for y is created that is pre-filled with 20

**709.** How does interact link the widgets it creates to the function it is given?

- A) The function's return value is written back into the widgets
- B) The widgets are drawn inside the figure that the function creates
- C) The function is called once and its result reused for every widget state
- D) The output values of the widgets are passed as arguments to the function

**710.** Select all that apply. Which statements about using interact as a decorator, as below, are consistent with the lecture?  *(select all that apply)*

```python
@widgets.interact(x=10)
def f(x):
    return x
```

- A) It may make the code more readable
- B) It can only be applied to functions with a single argument
- C) It has to be located together with the function declaration
- D) It works well for initial prototyping and exploratory coding
- E) It requires every widget to be created explicitly, e.g. widgets.IntSlider

**711.** In the lecture's terms, what distinguishes a filtering interactive experience from a highlighting one?

- A) Filtering selects which data is displayed; highlighting sets which displayed elements are emphasised
- B) Filtering changes the colour palette of the plot; highlighting changes the limits of its axes
- C) Filtering needs explicitly created widgets; highlighting only works with abbreviated interact
- D) Filtering emphasises the selected elements; highlighting removes the unselected data from view

**712.** A scatter plot shows videos from four channels. The viewer should be able to show any combination of the channels (one, two, three or all four). Following the lecture, which control is the better choice and why?

- A) A drop-down menu, since five entries are enough to cover every combination
- B) A single integer slider from 1 to 4, with one position for each channel
- C) One checkbox per channel, so each channel can be turned on or off individually
- D) A text box in which the viewer types the names of the channels to show

**713.** In this checkbox example, unchecking a channel makes the remaining channels change colour. Why?

```python
@widgets.interact(nba=True, sportsnet=True, formula1=True, dazn=True)
def f(nba, sportsnet, formula1, dazn):
    channels = []
    if nba: channels.append('NBA')
    if sportsnet: channels.append('SPORTSNET')
    if formula1: channels.append('FORMULA 1')
    if dazn: channels.append('DAZN Canada')
    df = df_master[df_master.channel_title.isin(channels)]
    sns.scatterplot(x='likes', y='comment_count', data=df,
                    hue='channel_title', style='channel_title')
```

- A) ipywidgets resets Matplotlib's colour cycle whenever a checkbox is clicked
- B) A differently filtered DataFrame is passed to Seaborn, so hues are assigned afresh
- C) The fixed axis limits force Seaborn to choose a new colour map on each call
- D) Checkboxes return strings rather than booleans, which confuses the hue mapping

**714.** Compared with passing only top4_channels.to_list(), what problem does adding 'All' to the list solve?

```python
@widgets.interact(channel=['All'] + top4_channels.to_list())
def f(channel):
    if channel == 'All':
        df = df_master[df_master.channel_title.isin(top4_channels)]
    else:
        df = df_master[df_master.channel_title == channel]
    fig, ax = plt.subplots()
    sns.scatterplot(x='likes', y='comment_count', data=df,
                    hue='channel_title', style='channel_title', ax=ax)
```

- A) Without it, interact would create a text box rather than a drop-down menu
- B) Without it, the point colours would change whenever a channel is chosen
- C) Without it, the function would run continuously while the menu is open
- D) Without it, the viewer could only look at one channel in isolation

**715.** Select all that apply. The function below is one of the notebook's highlighting examples. Which techniques does the Lecture 21 notebook use to highlight the videos of the selected month?  *(select all that apply)*

```python
@widgets.interact(month=months_dict)
def f(month):
    df = df_master[df_master.channel_title.isin(top4_channels)].copy()
    df['sizes'] = df.trending_month.apply(lambda x: 2 if (x == month) else 1)
    fig, ax = plt.subplots(figsize=(9, 6))
    sns.scatterplot(x='likes', y='comment_count', data=df, size='sizes',
                    hue='channel_title', style='channel_title')
```

- A) Add a column that is 2 for the selected month and 1 otherwise, and map it to point size
- B) Drop the rows of every other month from the DataFrame before plotting
- C) Draw the selected month's points in colour and all the other points in gray
- D) Shrink the axis limits so that only the selected month's points fit in frame

**716.** In this explicitly created widget, what does description= do?

```python
@widgets.interact(month=widgets.Dropdown(options=months_dict, description="Month:"))
def f(month):
    ...
```

- A) Sets the label displayed to the user for the widget
- B) Sets the tooltip shown when hovering over the figure
- C) Sets the title of the Matplotlib Axes that is drawn
- D) Sets the name of the function argument that is filled

**717.** Select all that apply. According to the lecture, what do you gain by creating widgets explicitly (for example widgets.Dropdown(...)) instead of using the abbreviated form of interact?  *(select all that apply)*

- A) Access to extra arguments such as description=
- B) Direct mouse interaction with points inside the Matplotlib figure
- C) Access to many more widget types, such as radio buttons
- D) The ability to set continuous_update=False on a slider
- E) Automatic caching, so that the function is never re-executed

**718.** The lecture swaps a drop-down for widgets.RadioButtons in two places: choosing among 'All' plus four channels, and choosing among twelve months. What does it conclude?

- A) Radio buttons are better in both cases because every option stays visible
- B) Radio buttons cannot take a dictionary of options, so the month version fails
- C) Radio buttons may suit the five channel options, but twelve months may be too cluttered
- D) Radio buttons suit the twelve months, but the channel list needs checkboxes instead

**719.** The function below is expensive to run. What does continuous_update=False change?

```python
@widgets.interact(ci=widgets.IntSlider(value=95, min=1, max=99, step=1,
                                       continuous_update=False))
def f(ci):
    fig, ax = plt.subplots(figsize=(7, 5))
    sns.lineplot(x='trending_month', y='views', data=df, legend=False,
                 hue='channel_title', ax=ax, errorbar=('ci', ci))
```

- A) The slider can only be moved with the arrow keys and can no longer be dragged
- B) The function runs only when the mouse is released, not while dragging
- C) The function runs once when the cell is executed and never again
- D) A Run Interact button is added that must be clicked to update the plot

**720.** How does the behaviour of this code differ from the same function decorated with widgets.interact?

```python
@widgets.interact_manual(ci=(1, 99, 1))
def f(ci):
    fig, ax = plt.subplots(figsize=(7, 5))
    sns.lineplot(x='trending_month', y='views', data=df, legend=False,
                 hue='channel_title', ax=ax, errorbar=('ci', ci))
```

- A) All of the widgets must now be created explicitly by hand
- B) The slider is now placed inside the Matplotlib figure itself
- C) The user now types the value instead of dragging a slider
- D) A Run Interact button is added, and the function runs only when it is clicked

**721.** Select all that apply. An interact slider drives a plot whose confidence intervals are expensive to compute, so dragging the slider lags. Which remedies does the lecture give?  *(select all that apply)*

- A) Create the slider explicitly with continuous_update=False
- B) Wrap the slider's value in widgets.fixed
- C) Use interact_manual so the plot updates only on a button click
- D) Run the magic %matplotlib inline before the cell
- E) Replace the slider's tuple with a dictionary of values

**722.** Select all that apply. Which limitations of the ipywidgets framework does the lecture describe?  *(select all that apply)*

- A) The UI elements are outside the physical space of the visualization
- B) Widgets cannot be connected to functions with more than one argument
- C) Mouse-over events do not work directly with elements of the Matplotlib figure
- D) Panning or scrolling within the visualization frame is difficult to create
- E) Only numeric widgets (sliders and number boxes) are available

**723.** What does f receive from the widget below?

```python
def f(x):
    print(x)

widgets.interact(f, x=widgets.IntRangeSlider(value=[1, 5], min=0, max=100, step=2));
```

- A) A tuple holding the selected minimum and maximum, such as (1, 5)
- B) A single integer, the midpoint between the two handles
- C) Two separate calls, one for the value of each handle
- D) A list of every integer lying between the two handles

**724.** Select all that apply. Which statements about the control created below, and the related IntText and FloatText widgets, match the lecture?  *(select all that apply)*

```python
widgets.interact(f, x=widgets.BoundedFloatText(min=0, max=100, step=10.0));
```

- A) The output is restricted to numeric values
- B) It passes a (min, max) tuple to the connected function
- C) It adds a spin box whose increment is set with step=
- D) The Bounded versions allow a minimum and a maximum to be set
- E) It can only be created through the abbreviated form of interact

**725.** Select all that apply. Which of these are selection widgets that the lecture demonstrates for choosing from a list of options?  *(select all that apply)*

```python
options = ['red', 'green', 'blue', 'yellow', 'purple']
widgets.interact(f, x=widgets.ToggleButtons(options=options));
```

- A) widgets.ToggleButtons
- B) widgets.BoundedFloatText
- C) widgets.SelectionSlider
- D) widgets.IntRangeSlider
- E) widgets.SelectMultiple
- F) widgets.RadioButtons

**726.** A viewer should be able to pick several colours at once from the list below. Which line uses the widget from the lecture that is designed for this?

```python
options = ['red', 'green', 'blue', 'yellow', 'purple']
```

- A) widgets.interact(f, x=widgets.Dropdown(options=options));
- B) widgets.interact(f, x=widgets.RadioButtons(options=options));
- C) widgets.interact(f, x=widgets.SelectMultiple(options=options));
- D) widgets.interact(f, x=widgets.SelectionSlider(options=options));

**727.** Which pairing of widget and control is correct according to the Lecture 21 notebook?

- A) widgets.ColorPicker: a slider that moves along a colour map
- B) widgets.DatePicker: a pop-up date selection
- C) widgets.Select: a pop-up calendar of days
- D) widgets.ToggleButtons: a numeric spin box

**728.** Select all that apply. After the code below runs, which statements about the widget object w match the lecture?  *(select all that apply)*

```python
w = widgets.RadioButtons(options=['views', 'likes', 'comment_count'])
w
```

- A) Displayed on its own, w is not hooked up to anything; its output goes nowhere
- B) Each time w is displayed, an independent copy with its own state is made
- C) w can be passed to interact afterwards, as in widgets.interact(f, x=w)
- D) w has only one state, even if it is displayed multiple times
- E) Once stored in a variable, a widget can no longer be used with interact

**729.** What does the line c.on_click(clicked) do?

```python
c = widgets.Button(description="Click Me")
out = widgets.Output()

def clicked(v):
    with out:
        print("Button was clicked!")

c.on_click(clicked)
display(c, out)
```

- A) Calls clicked once immediately and then disables the button
- B) Replaces the button's label with the return value of clicked
- C) Connects the button to interact so that a slider is created
- D) Registers clicked as the function to run when the button is clicked

**730.** How does interact arrange several widgets by default, and what does the lecture use to change this?

- A) Stacked one on top of the other; container widgets such as HBox and VBox change it
- B) Side by side in a single row; the layout= argument of interact changes it
- C) In a two-by-two grid of controls; wrapping values in widgets.fixed changes it
- D) In tabs, one tab per widget; the magic %matplotlib widget changes it

**731.** What is the role of the dictionary passed to widgets.interactive_output?

```python
box = widgets.HBox([yaxis_widget, uncertainty_widget, ci_widget, title_widget])

out = widgets.interactive_output(f, {'yaxis': yaxis_widget,
                                     'uncertainty': uncertainty_widget,
                                     'ci': ci_widget,
                                     'title': title_widget})

display(box, out)
```

- A) It gives the label text that is shown beside each widget
- B) It sets the left-to-right order of the widgets in the HBox
- C) It maps each argument name of f to the widget that supplies its value
- D) It lists the default values used before the user interacts

**732.** Select all that apply. The four widgets below were each created explicitly and stored in variables. Which statements about this code are true?  *(select all that apply)*

```python
box = widgets.HBox([yaxis_widget, uncertainty_widget, ci_widget, title_widget])

out = widgets.interactive_output(f, {'yaxis': yaxis_widget,
                                     'uncertainty': uncertainty_widget,
                                     'ci': ci_widget,
                                     'title': title_widget})

display(box, out)
```

- A) The four controls are laid out horizontally instead of being stacked vertically
- B) HBox itself calls f whenever one of its child widgets changes
- C) interactive_output, rather than interact, hooks the controls up to f here
- D) display(box, out) is what renders the controls and the output
- E) The pattern only works if the widgets are created inline inside the HBox call

**733.** With the layout below, which control appears directly underneath the Y-axis drop-down (yaxis_widget)?

```python
vbox_left = widgets.VBox([yaxis_widget, title_widget])
vbox_right = widgets.VBox([uncertainty_widget, ci_widget])

ui = widgets.HBox([vbox_left, vbox_right])
```

- A) The uncertainty checkbox (uncertainty_widget)
- B) The title text box (title_widget)
- C) The confidence interval slider (ci_widget)
- D) None; all four controls sit in a single row

**734.** Select all that apply. Which of the following does the lecture list as container widgets used to control the placement of other widgets?  *(select all that apply)*

- A) widgets.GridBox
- B) widgets.ToggleButtons
- C) widgets.Tab
- D) widgets.DatePicker
- E) widgets.Accordion
- F) widgets.SelectionSlider

**735.** What does the last line of this code achieve?

```python
ui = widgets.VBox([yaxis_widget, title_widget, uncertainty_widget, ci_widget])

out = widgets.interactive_output(f, {'yaxis': yaxis_widget,
                                     'uncertainty': uncertainty_widget,
                                     'ci': ci_widget,
                                     'title': title_widget})

widgets.HBox([ui, out])
```

- A) The figure is drawn twice, once for each of the two containers
- B) The controls are hidden until the figure has been clicked
- C) The controls are stacked above the figure, as interact would do
- D) The column of controls and the figure output are shown side by side

**736.** Which name completes the blank so that the four controls are placed in a two-by-two arrangement, as in the lecture?

```python
ui = widgets.______(top_left=yaxis_widget,
                     bottom_left=title_widget,
                     top_right=uncertainty_widget,
                     bottom_right=ci_widget)
```

- A) TwoByTwoLayout
- B) GridBox
- C) Accordion
- D) Tab

**737.** What does the first line of this cell do, according to the lecture?

```python
%matplotlib widget

sns.lineplot(x='trending_date', y='views', data=df, errorbar=None)
```

- A) Converts every Matplotlib figure into an ipywidgets slider
- B) Reverts Matplotlib to the static images used earlier in the course
- C) Turns on Matplotlib's interactive figures, relying on the ipympl library
- D) Exports the figure as a standalone web application

**738.** Select all that apply. Which statements about Matplotlib's native interactivity match the Lecture 21 notebook?  *(select all that apply)*

- A) It adds panning, scrolling and zooming to the figure
- B) It behaves identically whatever the library versions and backend
- C) %matplotlib inline turns the interactivity off again
- D) It is switched on by passing interactive=True to interact
- E) On Jupyter Notebook older than version 7, %matplotlib notebook may be needed

**739.** Select all that apply. Which statements about Voila match the lecture?  *(select all that apply)*

- A) It turns Jupyter notebooks into standalone web applications
- B) It is an IPython magic that enables zooming in Matplotlib figures
- C) It pre-calculates the code cells and presents the results as a formatted webpage
- D) It is run from a command line, e.g. voila your_notebook.ipynb
- E) It saves each Matplotlib figure in a vector graphics format

**740.** Select all that apply. The Jupyter Widgets documentation page shown on the Lecture 21 slides groups widgets into kinds. Which of these does it give as examples of container controls?  *(select all that apply)*

- A) Tabs
- B) Sliders
- C) Accordions
- D) Checkboxes
- E) Grid layouts
- F) Text inputs

**741.** A dashboard needs one control with which the viewer picks both a lower and an upper year to restrict a line plot. Which line creates the best-suited widget from the lecture?

- A) w = widgets.IntSlider(value=2015, min=2000, max=2024)
- B) w = widgets.IntRangeSlider(value=[2010, 2020], min=2000, max=2024)
- C) w = widgets.BoundedIntText(value=2015, min=2000, max=2024)
- D) w = widgets.Dropdown(options=[2000, 2012, 2024])

**742.** Which controls does this call create, in the order of the arguments?

```python
def f(yaxis, uncertainty, ci, title):
    if not uncertainty:
        ci = 0
    fig, ax = plt.subplots()
    sns.lineplot(x='trending_date', y=yaxis, data=df, errorbar=('ci', ci), ax=ax)
    ax.set_title(title)

widgets.interact(f, yaxis=['views', 'likes', 'comment_count'],
                 uncertainty=False,
                 ci=(1, 99, 1),
                 title="Trending YouTube Videos");
```

- A) Radio buttons, toggle button, range slider, text box
- B) Drop-down menu, checkbox, floating point slider, drop-down menu
- C) Text box, checkbox, integer slider, text box
- D) Drop-down menu, checkbox, integer slider, text box

**743.** This cell is meant to show a drop-down that switches the y variable of the line plot, but it does not work. Which line is at fault, and why?

```python
def f(yaxis):
    sns.lineplot(x='trending_date', y=yaxis, data=df)

widgets.interact(f, y=['views', 'likes', 'comment_count']);
```

- A) Line 1: a function used with interact may not take any arguments
- B) Line 2: sns.lineplot cannot be called inside a function used with interact
- C) Line 4: the keyword y= does not match the function's argument name, yaxis
- D) Line 4: a list of strings creates a text box, so no drop-down appears

**744.** months holds the month numbers present in the data. What does the drop-down created below show, and what does f receive?

```python
months_names = ['January', 'February', 'March', 'April', 'May', 'June',
                'July', 'August', 'September', 'October', 'November', 'December']
months_dict = dict(zip(months_names, months))

@widgets.interact(month=months_dict)
def f(month):
    ...
```

- A) It shows month numbers and passes the month name
- B) It shows month names and passes the corresponding month number
- C) It shows month names and passes the month name as a string
- D) It shows (name, number) pairs and passes the pair as a tuple

**745.** Select all that apply. Which statements about the control created by this code are correct?  *(select all that apply)*

```python
@widgets.interact(ci=widgets.IntSlider(value=95, min=1, max=99, step=1,
                                       continuous_update=False,
                                       description='CI:'))
def f(ci):
    sns.lineplot(x='trending_date', y='views', data=df,
                 errorbar=('ci', ci))
```

- A) The slider starts at 95 and runs from 1 to 99 in steps of 1
- B) A Run Interact button is shown underneath the slider
- C) f is re-run only when the mouse is released, not while the slider is being dragged
- D) The slider is labelled 'ci', because that is the name of the function argument
- E) The label next to the slider reads 'CI:'

**746.** Select all that apply. top4_channels holds four channel names. Which statements about this code are correct?  *(select all that apply)*

```python
@widgets.interact(channel=['All'] + top4_channels.to_list())
def f(channel):
    df = df_master
    if channel != 'All':
        df = df[df.channel_title == channel]
    sns.scatterplot(x='views', y='likes', data=df)
```

- A) A drop-down with five entries is shown
- B) The viewer can show two of the four channels at the same time
- C) Choosing 'All' plots the data without filtering by channel
- D) This is a filtering interaction, not a highlighting one
- E) The channels that are not chosen stay in the plot, drawn in gray

**747.** Select all that apply. Which statements about the controls produced by this code are correct?  *(select all that apply)*

```python
@widgets.interact(x=(0, 10), y=widgets.fixed(20), flag=True)
def f(x, y, flag):
    print(x, y, flag)
```

- A) x gets a slider running from 0 to 10
- B) y gets a slider running from -20 to 60
- C) No control is shown for y, and f always receives 20 for it
- D) flag gets a checkbox
- E) flag gets a text box containing the word True


## L22 Spatial data

**748.** Select all that apply. Which statements describe a choropleth map as defined in the lecture?  *(select all that apply)*

- A) The space is partitioned into distinct, defined regions with clear boundaries
- B) A dot is drawn at the centre of each region and sized by the data value
- C) The regions are collectively arranged to form the entire landscape
- D) Each region is coloured according to a quantitative variable
- E) The regions must be redrawn as equal-area shapes before colouring

**749.** Select all that apply. According to the lecture, which statements about what choropleth maps are good for are correct?  *(select all that apply)*

- A) They are useful for seeing spatial patterns
- B) They are less useful for reading precise values
- C) They work best with a detailed road network drawn underneath
- D) Labelling each region with its value is an option if regions are few and space permits
- E) They are the preferred chart for comparing exact values between two regions

**750.** A choropleth of population density by province is drawn on top of a detailed basemap showing roads, rivers and town names. What does the lecture say about this?

- A) A choropleth must never be drawn over any kind of background map
- B) Geographic details that add no value to the interpretation should be left out
- C) Basemaps are only permitted when the Web Mercator projection is used
- D) The roads should be coloured using the same quantitative variable

**751.** A map of census tracts around New York City colours each tract by household emissions: green at about 20 tons of CO2 per household, a pale neutral at about 40 (marked NATIONAL AVERAGE on the legend), and dark orange at 70. What kind of colour scale is this, and why does it suit the data?

- A) A sequential scale, because emissions can only increase from zero
- B) A categorical scale, because each tract is its own category
- C) A diverging scale, separating tracts below the national average from those above
- D) A cyclic scale, because the colours wrap around to green again

**752.** A municipality-level map of Europe uses shades of blue for population decline, a light neutral for no change and shades of orange for growth. Which reading is consistent with what the lecture says choropleths are for?

- A) It lets the reader read off the exact growth rate of each municipality
- B) It shows where population grows or declines as a spatial pattern
- C) It shows absolute population, so the largest cities dominate the map
- D) It shows the route people take when moving between municipalities

**753.** Which assumption does the lecture say every choropleth map makes?

- A) Each data value has been normalised by the area of its region
- B) Each data value was measured at the centroid of its region
- C) Each data value is independent of the values of neighbouring regions
- D) Each data value is representative for the whole of its spatial region

**754.** Two choropleths show the same US labour statistic, one by state and one by county. The county map shows dark pockets along the southern border inside states that the state map fills with a uniform mid-blue. What does this illustrate?

- A) Projection distortion: counties near the border are stretched
- B) Granularity: one value for a large region hides the variation inside it
- C) Absolute data: the county map counts people instead of using rates
- D) Colour blindness: the state map uses an unsafe palette

**755.** A county-level choropleth of Texas shows the total number of cases of an illness per county. The counties containing Dallas, Houston and San Antonio are dark red and almost everything else is dark green. What is the main problem according to the lecture?

- A) The map mostly shows where people live; data that is a consequence of population should be made relative
- B) Texas should be drawn with the Mollweide projection so that county areas are correct
- C) Counties are too fine a granularity for the values to be representative
- D) The legend should be replaced by a label on every one of the counties

**756.** gdf holds one row per country with the columns Athletes (number of Olympic athletes) and pop_est (population). In terms of the lecture's guidance on choropleths, what does the first line accomplish?

```python
gdf['normalized_athletes'] = gdf['Athletes'] / gdf['pop_est']

fig, ax = plt.subplots(figsize=(12, 8))
gdf.plot('normalized_athletes', cmap='YlOrRd', ax=ax)
```

- A) It converts the athlete counts to a logarithmic scale
- B) It reprojects the athlete counts into the map's coordinate reference system
- C) It turns an absolute count into a relative one, so the map is not just a map of population
- D) It fills in zero for the countries that have no athletes

**757.** Select all that apply. Which statements about map projections match the lecture?  *(select all that apply)*

- A) Flattening the Earth's surface is called projection
- B) The Earth's surface is a 3D surface in a 2D space
- C) There are many ways to handle projection
- D) Mathematically mapping to a flat Cartesian coordinate system can introduce errors
- E) For a given Earth model there is only one valid projection

**758.** Which three map projection families are shown in the lecture?

- A) Cylindrical, spherical and elliptical
- B) Linear, logarithmic and polar
- C) Conic, cubic and geodesic
- D) Cylindrical, conic and planar

**759.** How does the lecture describe the Mercator projection and its distortion?

- A) A planar projection from a centre point; the outer regions are severely distorted
- B) A cylindrical projection unrolled into a flat surface; Antarctica is exaggerated
- C) A pseudo-cylindrical projection; regions near the two poles are compressed
- D) A conic projection; it is accurate specifically for North America

**760.** Which projection does the lecture describe as pseudo-cylindrical, highly accurate for the proportions of areas, compressed near the north and south poles, and used for all-sky maps of the cosmic microwave background?

- A) Mercator
- B) Azimuthal equidistant
- C) Mollweide
- D) Lambert conformal conic

**761.** Select all that apply. Which statements about the azimuthal projection match the lecture?  *(select all that apply)*

- A) It is a planar projection
- B) It is the projection used by Google Maps
- C) All points are drawn at proportionally correct distances from a chosen centre point
- D) Inner regions are reasonably accurate but outer regions are severely distorted
- E) It preserves the proportions of areas across the whole map
- F) It is the projection that appears on the United Nations flag

**762.** Two outline maps of Canada are shown side by side. In the left map the southern border of the prairie provinces is a straight horizontal line, the provincial boundaries run vertically and the Arctic islands look very large. In the right map the southern border curves and the provincial boundaries fan out towards the south. Which coordinate reference systems does the lecture attach to them?

- A) Left: EPSG:3857 (Web Mercator); right: EPSG:3347 (Lambert conic)
- B) Left: ESRI:54009 (Mollweide); right: EPSG:4326 (latitude, longitude)
- C) Left: EPSG:3347 (Lambert conic); right: EPSG:3857 (Web Mercator)
- D) Left: ESRI:54032 (azimuthal); right: EPSG:3857 (Web Mercator)

**763.** The Earth's equatorial radius (6378.137 km) and polar radius (6356.752 km) differ by only a fraction of a percent. Why does the lecture say this small difference matters?

- A) It makes the colours of a choropleth appear darker near the equator
- B) It forces every map of the Earth to use a conic projection method
- C) It means latitude and longitude cannot be used to locate any place
- D) It matters for the precise position of cities, roads, buildings and satellites

**764.** Select all that apply. Which statements about WGS 84 (World Geodetic System) match the lecture?  *(select all that apply)*

- A) It is one of the most common Earth models
- B) It is a projection method that maps the Earth to a flat image
- C) It applies corrections to an ellipsoid, determined through measurements of local gravity
- D) It is the system used by GPS
- E) It is tuned to give its best accuracy specifically in North America
- F) It is globally consistent to within 1 m

**765.** According to the notebook, a coordinate reference system used to draw the Earth's surface in 2D is composed of which two parts?

- A) A shapefile of regions and a matching GeoJSON file
- B) A 3D model of the Earth and a projection method
- C) A grid of latitude lines and a colour map for regions
- D) A centroid for each region and a tileset for the basemap

**766.** Select all that apply. After the code below, which statements about the CRS now used by gdf are correct according to the lecture?  *(select all that apply)*

```python
gdf = gdf.to_crs('EPSG:3347')

fig, ax = plt.subplots(figsize=(12, 8))
gdf[gdf.continent == 'North America'].plot('Athletes', cmap='YlOrRd', ax=ax)
```

- A) It is the system used by Statistics Canada for displaying maps of Canada
- B) It uses the North American Datum rather than WGS 84 as its Earth model
- C) It uses a Lambert conformal conic projection
- D) It is the only coordinate reference system that Folium can use
- E) It is intended for showing every continent of the world equally well

**767.** Select all that apply. Which descriptions of the files that make up a shapefile are correct?  *(select all that apply)*

- A) .shp contains the geometrical shapes
- B) .dbf contains the projection and coordinate reference system
- C) .shx contains an index into the .shp file
- D) .dbf contains the quantitative data associated with the map
- E) .prj is required and contains the colour map

**768.** A colleague emails you only the file countries.shp. According to the lecture, why is this one file not enough to comprise the map and its data?

- A) A .shp file only stores a rasterized picture of the map
- B) A .shp file has to be converted to GeoJSON by Folium first
- C) A .shp file holds the data values, but the shapes live in the .prj file
- D) A collection of files is needed: .shx indexes the shapes and .dbf holds the data

**769.** gdf is read from a shapefile that has the columns pop_est, continent, name and geometry. What are a, b and c?

```python
gdf = gpd.read_file('countries.shp')

a = type(gdf[['continent', 'geometry']])
b = type(gdf[['pop_est', 'continent', 'name']])
c = type(gdf['geometry'])
```

- A) GeoDataFrame, GeoDataFrame, GeoSeries
- B) GeoDataFrame, DataFrame, GeoSeries
- C) DataFrame, DataFrame, Series
- D) GeoDataFrame, DataFrame, GeoDataFrame

**770.** Select all that apply. Which statements about GeoPandas match the lecture?  *(select all that apply)*

- A) It extends the pandas DataFrame to support geographic data
- B) Its plots are drawn with a JavaScript backend rather than Matplotlib
- C) GeoDataFrame and GeoSeries are subclasses of the pandas DataFrame and Series
- D) You can do everything with a GeoDataFrame that you can do with a pandas DataFrame
- E) The geometry column stores the colour assigned to each region

**771.** What does geodatasets.get_path('ny bb') do in this code?

```python
path = geodatasets.get_path('ny bb')
gdf = gpd.read_file(path)
```

- A) Returns a GeoDataFrame of the boroughs of New York
- B) Returns the EPSG code of the data set's coordinate reference system
- C) Downloads the data set if needed and returns the local file path to it
- D) Plots the data set using a default colour map

**772.** gdf was read from a shapefile as below. Which call writes it out as a GeoJSON file, as done in the notebook?

```python
gdf = gpd.read_file('countries.shp')
```

- A) gdf.to_csv('countries-write.geojson', geometry=True)
- B) gdf.to_file('countries-write.geojson', driver='GeoJSON')
- C) gpd.write_json(gdf, 'countries-write.geojson')
- D) gdf.to_crs('countries-write.geojson')

**773.** gdf holds a world map in latitude and longitude. What does this code do, and why does it work?

```python
ax = gdf.plot()

ax.set_xlim((-180, -40))
ax.set_ylim((0, 90))
```

- A) It reprojects the data into a North American coordinate reference system
- B) It filters gdf so that only the North American rows remain
- C) It works only because Folium wraps the returned Axes object
- D) It zooms in on North America; the plot is built on Matplotlib, so axes limits can be set

**774.** gdf has one row per country on the map, and df_athletes has one row per NOC code that has competed at the Olympics. Why does the notebook use how='left' followed by fillna(0)?

```python
gdf = gdf.merge(df_athletes, on='NOC', how='left')
gdf = gdf.fillna(0)
```

- A) The left merge keeps every country on the map; those without Olympic data get NaN, which is then set to 0
- B) The left merge drops the countries without athletes; fillna then restores their geometry
- C) The left merge keeps only the athletes' rows; fillna then removes duplicated NOC codes
- D) The left merge changes the coordinate reference system; fillna(0) resets it to WGS 84

**775.** Select all that apply. Which statements about this call are correct?  *(select all that apply)*

```python
fig, ax = plt.subplots(figsize=(12, 8))

gdf.plot('normalized_athletes', cmap='YlOrRd', ax=ax)
```

- A) 'normalized_athletes' names the column used to colour the regions
- B) The call returns an interactive Leaflet map that can be panned
- C) cmap='YlOrRd' selects the colour map
- D) ax=ax draws the map on an existing Matplotlib Axes
- E) The named column has to be categorical for a choropleth

**776.** What does this code draw?

```python
gdf = gpd.read_file('countries.shp')
gdf.plot()
```

- A) A choropleth coloured by the first numeric column of gdf
- B) An interactive map with OpenStreetMap tiles underneath
- C) Just the map: every region in one colour, no variable encoded
- D) A proportional symbol map with one dot for each region

**777.** What kind of map does this code produce?

```python
centroid = gdf.centroid

fig, ax = plt.subplots(figsize=(12, 8))

gdf.plot(ax=ax, color='white', edgecolor='black')

centroid.plot(markersize=gdf['Athletes']/10,
              color='#bb0000', edgecolor='black',
              ax=ax)
```

- A) A choropleth: each country is filled with a shade of red according to its athletes
- B) A proportional symbol map: a dot at each country's centroid, sized by its number of athletes
- C) A dot density map: one dot per ten athletes scattered inside each country
- D) A heat map: athlete counts binned onto a regular latitude and longitude grid

**778.** What does the variable centroid hold after this line?

```python
centroid = gdf.centroid
```

- A) A single point at the centre of the whole map
- B) A new GeoDataFrame with all of the original columns
- C) A list of the area of each polygon in square metres
- D) A GeoSeries with one point per row: the centroid of each polygon

**779.** Select all that apply. Before this line, gdf.crs reports WGS 84 with no projection. Which statements are true after it runs?  *(select all that apply)*

```python
gdf = gdf.to_crs("EPSG:3857")
```

- A) The projection method is now Web Mercator
- B) The values in the Athletes column are rescaled to the new units
- C) The Earth model is still WGS 84
- D) The coordinate values stored in the geometry column have changed
- E) gdf.crs keeps reporting the old CRS until the file is read again

**780.** For the data read below, gdf.crs reports WGS 84, which contains only the 3D Earth model. What does gdf.plot() do in that case?

```python
gdf = gpd.read_file('countries.shp')
gdf.crs
gdf.plot()
```

- A) It plots the latitude and longitude coordinates directly onto an x-y plane
- B) It applies Web Mercator, which is the default projection of GeoPandas
- C) It draws nothing until to_crs has been called with a projection
- D) It renders the Earth as a 3D globe that can be rotated

**781.** Select all that apply. With gdf read as below, which calls are paired with the correct description according to the notebook?  *(select all that apply)*

```python
gdf = gpd.read_file('countries.shp')
```

- A) gdf.to_crs('EPSG:3857') reprojects to Web Mercator
- B) gdf.to_crs('EPSG:3347') reprojects to Mollweide
- C) gdf.to_crs('ESRI:54009') reprojects to Mollweide
- D) gdf.to_crs('ESRI:54032') reprojects to an azimuthal equidistant projection
- E) gdf.to_crs('EPSG:4326') reprojects to Lambert conformal conic

**782.** gdf holds the world map with an Athletes column merged in. What does the figure show?

```python
gdf = gdf.to_crs('ESRI:54009')

fig, ax = plt.subplots(figsize=(12, 8))
gdf.plot('Athletes', cmap='YlOrRd', ax=ax)
```

- A) A choropleth of athlete counts drawn in the Web Mercator projection
- B) A proportional symbol map of athlete counts in the Mollweide projection
- C) A choropleth of athlete counts drawn in the Mollweide projection
- D) A choropleth of athlete counts drawn in an azimuthal equidistant projection

**783.** The notebook converts the same GeoDataFrame through several coordinate reference systems, as below, and then cautions against doing this. Why?

```python
gdf = gdf.to_crs("EPSG:3857")
gdf = gdf.to_crs('ESRI:54009')
gdf = gdf.to_crs('ESRI:54032')
gdf = gdf.to_crs('EPSG:3347')
```

- A) GeoPandas allows at most three to_crs calls on one GeoDataFrame
- B) Repeated changes may introduce errors, seen as visual artifacts
- C) Each conversion deletes all of the columns other than geometry
- D) Each conversion halves the number of points in every polygon

**784.** Select all that apply. Which statements about Folium match the lecture?  *(select all that apply)*

- A) It is built upon Leaflet, an open-source JavaScript library
- B) It is part of the Matplotlib ecosystem
- C) By default its tiles use data from OpenStreetMap
- D) Its maps can be panned and zoomed, much like Google Maps
- E) Its coordinate reference system can be changed with to_crs

**785.** What do the two arguments in this call specify?

```python
fmap = folium.Map(location=[47.6, -52.7], zoom_start=11)
fmap
```

- A) The width and height of the map, and its resolution in dpi
- B) The latitude and longitude limits of the map, and the number of tiles
- C) The centre location of the map and its starting zoom level
- D) The coordinate reference system of the map and its projection

**786.** Compared with folium.Map(location=[47.6, -52.7], zoom_start=11), what does adding the tiles= argument change?

```python
fmap = folium.Map(location=[47.6, -52.7], tiles="Cartodb Positron", zoom_start=11)
```

- A) The map uses a different tileset instead of the default OpenStreetMap one
- B) The map is drawn with Matplotlib instead of with Leaflet
- C) The map switches to the Mollweide projection for its tiles
- D) The map becomes a choropleth coloured by the tile values

**787.** In this code, what is the purpose of key_on=?

```python
c = folium.Choropleth(
    geo_data=gdf,
    name="choropleth",
    data=gdf,
    columns=["NOC", "Athletes"],
    key_on="feature.properties.NOC",
    fill_color="YlOrRd",
    legend_name="Number of Olympics")

c.add_to(fmap)
```

- A) It names the column whose values set the fill colour of each region
- B) It sets the keyboard key that toggles the layer on and off
- C) It gives the title of the legend that is drawn on the map
- D) It says which part of the geographic data links each shape to its data

**788.** Select all that apply. Which statements about this code are correct?  *(select all that apply)*

```python
c = folium.Choropleth(
    geo_data=gdf,
    name="choropleth",
    data=gdf,
    columns=["NOC", "Athletes"],
    key_on="feature.properties.NOC",
    fill_color="YlOrRd",
    legend_name="Number of Olympics")

c.add_to(fmap)
```

- A) geo_data= supplies the geographic shapes
- B) data= must be a different object from the one given to geo_data=
- C) columns= lists the identifier column and the value column taken from data=
- D) c.add_to(fmap) is what puts the choropleth onto the map
- E) fill_color= names the DataFrame column to colour by

**789.** gdf is a GeoDataFrame with the columns NOC, Athletes and geometry. One argument below does not follow the rule given in the notebook. Which one, and how should it read?

```python
fmap = folium.Map(location=[0, 0], zoom_start=2)

c = folium.Choropleth(
    geo_data=gdf,
    data=gdf,
    columns=["NOC", "Athletes"],
    key_on="NOC",
    fill_color="YlOrRd",
    legend_name="Number of Olympics")

c.add_to(fmap)
```

- A) geo_data=gdf should be geo_data=gdf.geometry.centroid
- B) key_on="NOC" should be key_on="feature.properties.NOC"
- C) columns=["NOC", "Athletes"] should be columns="Athletes"
- D) fill_color="YlOrRd" should be fill_color="Athletes"

**790.** A student wants the Folium choropleth below to appear in the Mollweide projection, so they reproject the GeoDataFrame first. According to the lecture, will the Folium map be drawn in Mollweide?

```python
gdf = gdf.to_crs('ESRI:54009')

fmap = folium.Map(location=[0, 0], zoom_start=2)
folium.Choropleth(geo_data=gdf, data=gdf,
                  columns=["NOC", "Athletes"],
                  key_on="feature.properties.NOC",
                  fill_color="YlOrRd").add_to(fmap)
```

- A) Yes, Folium draws whatever CRS the GeoDataFrame carries with it
- B) Yes, but only if tiles= is also set to a Mollweide tileset
- C) No, because Folium can only draw data stored as GeoJSON files
- D) No, Folium only uses EPSG:4326 and this cannot be customised

**791.** df has one row per athlete per event, with an athlete identifier ID and a country code NOC. What does df_athletes contain?

```python
df = pd.read_csv('olympic_athletes.csv')

df_athletes = (df[['ID', 'NOC']].groupby('NOC').nunique()
               .reset_index().rename(columns={'ID': 'Athletes'}))
```

- A) One row per athlete, with the number of countries they competed for
- B) One row per NOC code, with the number of unique athletes in a column named Athletes
- C) One row per NOC code, with the total number of rows (events) in a column named ID
- D) One row per event, with the athletes sorted by their NOC code

**792.** Select all that apply. gdf holds one row per country with an Athletes column. Which statements about this code are correct?  *(select all that apply)*

```python
centroid = gdf.centroid

fig, ax = plt.subplots(figsize=(12, 8))

gdf.plot(ax=ax, color='white', edgecolor='black')

centroid.plot(markersize=gdf['Athletes']/10,
              color='#bb0000', edgecolor='black',
              ax=ax)
```

- A) The first plot call draws the countries in white with black borders as the underlying map
- B) The colour of each dot varies with the number of athletes
- C) Both layers land on the same Axes because ax=ax is passed to each plot call
- D) A country with more athletes gets a larger dot
- E) Each dot is placed at the capital city of its country

**793.** Select all that apply. gdf is the world map (one row per country, with NOC and pop_est columns) and df_athletes has the columns NOC and Athletes. Which statements about this code are correct?  *(select all that apply)*

```python
gdf = gdf.merge(df_athletes, on='NOC', how='left')
gdf = gdf.fillna(0)

gdf['normalized_athletes'] = gdf['Athletes'] / gdf['pop_est']
```

- A) Rows are matched using the NOC column that both tables contain
- B) Countries that are missing from df_athletes are removed from the map
- C) Countries with no Olympic data end up with Athletes equal to 0
- D) normalized_athletes is the number of athletes per person
- E) normalized_athletes is the number of athletes per square kilometre

**794.** Select all that apply. A choropleth shows the total number of hospital beds in each Canadian province, drawn over a basemap with every highway and town name. Which criticisms follow from the lecture?  *(select all that apply)*

- A) Totals largely reflect how many people live in each province; a relative measure such as beds per person would be better
- B) A choropleth cannot be used for a quantitative variable such as a count
- C) The highways and town names add no value to the interpretation and should be left out
- D) One colour per province assumes the value is representative of the whole province, hiding variation inside it
- E) Provinces are not defined regions, so they cannot be used for a choropleth

**795.** Select all that apply. Which statements about the CRS that gdf uses after this line match the lecture?  *(select all that apply)*

```python
gdf = gdf.to_crs('EPSG:3857')
```

- A) It is the system favoured by Statistics Canada
- B) Its Earth model is WGS 84
- C) Its projection is Web Mercator
- D) It is highly accurate for the proportions of areas
- E) Its projection is the one used by Google Maps

**796.** Select all that apply. Suppose the country code column of gdf were named ISO instead of NOC. Which arguments of this call would have to change?  *(select all that apply)*

```python
c = folium.Choropleth(
    geo_data=gdf,
    name="choropleth",
    data=gdf,
    columns=["NOC", "Athletes"],
    key_on="feature.properties.NOC",
    fill_color="YlOrRd",
    legend_name="Number of Olympics")

c.add_to(fmap)
```

- A) geo_data=gdf
- B) columns=["NOC", "Athletes"]
- C) key_on="feature.properties.NOC"
- D) fill_color="YlOrRd"
- E) legend_name="Number of Olympics"

**797.** Select all that apply. Which pairings of a projection and its description match the lecture?  *(select all that apply)*

- A) Mercator: a cylindrical projection
- B) Mollweide: a pseudo-cylindrical projection
- C) Lambert conformal: a planar projection
- D) Azimuthal: a planar projection
- E) Web Mercator: a conic projection


## L23 Composition and finishing touches

**798.** According to the lecture, in the majority of cases using 3D charts for 2D data is:

- A) at best unnecessary and at worst hugely distorting
- B) at best engaging and at worst slow to render
- C) at best more precise and at worst harder to print
- D) at best neutral and at worst too colourful

**799.** Select all that apply. Which reasons does the lecture give for avoiding unjustified 3D?  *(select all that apply)*

- A) In 3D, items that are closer appear larger than items further away (perspective distortion)
- B) 3D charts cannot be used to display categorical data
- C) People are best at judging lengths in planar space, not 3D space
- D) Unnecessarily adding 3D does not help interpret the data
- E) 3D charts always need more colours than their 2D versions

**800.** A budget report shows a 3D exploded pie chart tilted away from the viewer. The slice at the front is labelled 34.0% and a slice at the back is labelled 13.3%; the eight labels add up to 100%. Which criticism from the lecture applies?

- A) The percentages do not sum to 100%, so the slices are mis-sized
- B) Perspective distortion: slices nearer the viewer look larger than they should
- C) The chart needs a logarithmic scale because the values differ so much
- D) The pie does not start from a zero baseline, so it is truncated

**801.** Select all that apply. Which statements belong to the lecture's 'eyes beat memory' guidance?  *(select all that apply)*

- A) Short-term memory is a limited resource
- B) Animating frames has a lower cognitive load than showing them all at once
- C) Consider side-by-side displays instead of interactive switching
- D) Try displaying a sequence of frames instead of animating them
- E) Earlier views should be hidden so that the viewer is not distracted

**802.** A designer shows twelve monthly maps as an animation with a play button, and viewers struggle to compare January with July. Which change does the lecture suggest?

- A) Speed the animation up so that less has to be remembered
- B) Render each of the maps in 3D to separate the months
- C) Replace the twelve maps with one pie chart per month
- D) Display the twelve frames as a sequence so the eye can hop between them

**803.** A chart on the slides plots a viewer's irritation level against update latency in seconds. What is the shape of the curve, and what does it mean?

- A) A straight line: every extra second of delay adds the same irritation
- B) A curve that flattens: beyond one second viewers stop noticing delay
- C) A curve that rises ever more steeply: irritation increases non-linearly with slowness
- D) A falling curve: viewers become more patient the longer they wait

**804.** Select all that apply. Which statements about the responsiveness of interactive features match the lecture?  *(select all that apply)*

- A) The user should not be left wondering whether their action has completed or been registered
- B) Visual updates should be kept to about 0.1 seconds, roughly reaction speed
- C) Larger, complex tasks should complete within a few seconds
- D) Any delay is acceptable provided the final plot is accurate
- E) Latency only matters for animations, not for filtering or highlighting

**805.** An ipywidgets slider re-runs an expensive computation for every intermediate value while it is dragged, so the plot trails several seconds behind the mouse. Which Lecture 23 best practice does this break?

- A) Eyes beat memory
- B) Interactivity should be responsive
- C) Overview, zoom and filter, details
- D) Maintain the integrity of your data

**806.** Select all that apply. Which statements match the lecture's 'overview, zoom and filter, details' guidance?  *(select all that apply)*

- A) A zoomed out view of all the data is often a good first visualization
- B) Details should be shown first, because an overview distracts from the story
- C) An overview gives the viewer a broad awareness and overall feel of the data and context
- D) Zooming in and filtering to specific subsets provides the specific, quantitative details of the story
- E) Once a filter is applied, the big picture is no longer needed

**807.** A sales dashboard opens directly on a table filtered to one store for one week. Viewers complain they cannot tell whether that week was typical. Which best practice suggests the fix?

- A) Start bar plots from zero: redraw the table as bars from a zero baseline
- B) No unjustified 3D: remove any depth effects from the table
- C) Overview, zoom and filter, details: begin with a zoomed out view of all the data for context
- D) Pie charts add to 100%: show the store's share of weekly sales

**808.** Select all that apply. Which statements about logarithmic scales match the lecture?  *(select all that apply)*

- A) Quantitative data that spans multiple orders of magnitude can be difficult to visualize
- B) Order of magnitude refers to the value scale of an item (10, 100, 1000, 1 million, ...)
- C) On a log axis the major tick marks are separated by equal-sized intervals of value
- D) On a base-10 log axis each major tick mark increases by a factor of 10
- E) Log axes are a device for hiding the smallest values from the viewer

**809.** A bar chart shows the four values 10, 100, 1,000 and 1,000,000 on a linear y axis running from 0 to 1,000,000. What does the viewer see?

- A) Four bars whose heights increase in equal steps from left to right
- B) Only the 1,000,000 bar is clearly visible; the others are almost flat at zero
- C) Four bars of the same height, because a linear axis rescales each bar
- D) The three small bars are visible, but the largest is clipped at the top

**810.** A histogram of the number of views of trending YouTube videos on a linear x axis puts nearly every video in the first bins, followed by a long, almost empty tail reaching 100M. Redrawn with a logarithmic x axis from 1K to 100M, the histogram is roughly bell-shaped. What does this demonstrate?

- A) The log scale has removed the outliers from the data set
- B) The linear histogram was drawn from too few of the videos
- C) A log axis can highlight important features of such data
- D) The log scale has converted the counts into percentages

**811.** On the log-scaled histogram of video views, two vertical lines are annotated: one sits at the peak of the bell shape and the other lies further to the right. How does the lecture label them?

- A) The line at the peak is the mean of the log values; the line to the right is the actual mean
- B) The line at the peak is the actual mean; the line to the right is the mean of the log values
- C) The line at the peak is the minimum; the line to the right is the maximum
- D) The line at the peak is the mode; the line to the right is the first quartile

**812.** Select all that apply. What does the lecture say about using log scales with different audiences?  *(select all that apply)*

- A) Not everyone will be comfortable understanding a log scale
- B) Log scales can reasonably be expected to be familiar in scientific contexts
- C) A log scale should be the default for every bar chart
- D) For a non-technical audience, consider whether a log scale is appropriate
- E) Human readable tick labels such as 10K, 100K, 1M and 10M can assist viewers

**813.** A scatter plot of board games has average rating on the y axis and number of ratings on the x axis, whose labelled ticks read 10, 100, 1000 and 10,000 at equal spacing. What does the equal spacing tell you about the x axis?

- A) It is a linear axis with some of the tick labels left out
- B) It is a logarithmic axis: equal distances correspond to multiplying by 10
- C) It is a categorical axis with four bins of games
- D) It is a reversed axis running from large values to small ones

**814.** A single bar shows the average of a distribution. Two points are drawn at the same distance from the top of the bar, one inside the bar and one above it. According to the lecture, how do viewers tend to judge them?

- A) The point inside the bar is judged more likely to belong to the distribution
- B) Both are judged equally likely, since they are equally far from the mean
- C) The point above the bar is judged more likely, since it is easier to see
- D) Neither is judged to belong, since a bar only shows a single value

**815.** A report compares the average exam score of three classes with three bars. Which alternative follows the lecture's advice?

- A) Plot the actual distributions, for example with box or violin plots
- B) Keep the bars but start the y axis at the lowest class average
- C) Keep the bars but render them in 3D with a shadow
- D) Replace the bars with a pie chart of the three averages

**816.** The pieces of a pie chart sum to only 65%. According to the lecture, how will a piece labelled 32% appear?

- A) Like roughly a third of the pie, as labelled
- B) Like roughly half of the pie rather than a third
- C) Like roughly two thirds of the pie
- D) Like roughly a fifth of the pie

**817.** Select all that apply. An infographic about marine debris shows a tilted 3D pie chart with exactly six slices, labelled 32%, 9%, 8%, 6%, 6% and 5%. Which problems from the lecture does it show?  *(select all that apply)*

- A) The labelled percentages sum to 66%, not 100%
- B) The x axis uses a logarithmic scale without saying so
- C) It uses 3D that the data does not require
- D) The 32% slice occupies far more than a third of the pie
- E) The bars do not start from a zero baseline

**818.** A bar chart titled 'Retail Sales Are Up 14%' has two bars labelled $543B and $614B on a y axis that runs from 500 to 640. What is the problem?

- A) The non-zero baseline exaggerates the 14% difference between the bars
- B) The two bars ought to be drawn as two slices of a pie chart instead
- C) The y axis ought to use a logarithmic scale for dollar amounts
- D) The value labels above the bars make the y axis redundant

**819.** Select all that apply. Which statements about axis baselines match the lecture?  *(select all that apply)*

- A) Bar plots should not start at a non-zero value
- B) It is ok to use other scales for line plots
- C) It is ok to use other scales for scatter plots
- D) Line plots must always start at zero as well
- E) A non-zero baseline on a bar plot will cause misinterpretation

**820.** Select all that apply. What does the lecture say about misleading viewers and about trust?  *(select all that apply)*

- A) Don't mislead your viewers, either intentionally or unintentionally
- B) Trust is hard to secure and easy to lose
- C) Misleading viewers unintentionally is not a concern for the creator
- D) If you lose trust, you lose your audience
- E) A misread visualization costs the viewer nothing once it is corrected

**821.** Select all that apply. Which items are on the lecture's list for maintaining a visualization's integrity?  *(select all that apply)*

- A) Ensure consistency in how area, size, scale or colour relates to the data
- B) Always sort the categories alphabetically
- C) Don't truncate bar plots
- D) Use an appropriate aspect ratio for line plots, as it affects the perceived steepness
- E) Use a log scale so that differences look smaller
- F) Avoid 3D unless it is required

**822.** A chart titled 'Gun deaths in Florida' has a y axis running from 0 at the top to 1,000 at the bottom, with the region above the line filled in red. After a law is enacted in 2005, the line moves sharply down the page. What is the problem?

- A) The x axis groups the years into decades, hiding the annual values
- B) The inverted y axis makes a rise in deaths look like a fall, misleading the viewer
- C) The red fill is not colour-blind safe, so the line cannot be seen
- D) The chart is a line plot, so its y axis should not include zero

**823.** A survey asks residents to rank six transport modes, where 1 is the MOST important and 6 the LEAST. A bar chart of the average rank has a y axis from 1.00 to 6.00; walking has the shortest bar (1.70) and taxis the tallest (4.20). Why is this an integrity problem?

- A) The tallest bar belongs to the least important mode, and the bars do not start at zero
- B) The six categories should have been sorted in alphabetical order on the x axis
- C) Average ranks cannot meaningfully be computed from the answers to a survey
- D) A bar chart cannot display more than five categories at the same time

**824.** The same time series is drawn twice as a line plot: once in a tall, narrow frame and once in a short, wide frame. According to the lecture, what changes between the two?

- A) The perceived steepness of the line
- B) The order of the data points along the line
- C) The values of the data that are plotted
- D) The number of categories on the x axis

**825.** Select all that apply. Which instructions appear in the lecture under maintaining the integrity of your data?  *(select all that apply)*

- A) Don't approximate
- B) Smooth away anomalies so that the story is cleaner
- C) Don't fudge numbers and don't make up data
- D) Double check your data source
- E) Round values so that pie charts reach exactly 100%
- F) Double check that the data is correct and makes sense given the field

**826.** In the lecture's grouping of standard visualization types, which pairing of chart and purpose is correct?

- A) Heat map: hierarchies
- B) Venn diagram: trends
- C) Radar plot: part-to-whole
- D) Bubble plot: correlations

**827.** Select all that apply. Which of these charts does the lecture group under distributions?  *(select all that apply)*

- A) Histogram
- B) Radar plot
- C) Violin plot
- D) Swarm plot
- E) Dendrogram
- F) Rug plot

**828.** Which two chart types appear in the lecture's grouping under both part-to-whole and hierarchies?

- A) Pie chart and Venn diagram
- B) Treemap and sunburst
- C) Dendrogram and Sankey diagram
- D) Heat map and radar plot

**829.** Under which heading does the lecture place Sankey diagrams and chord diagrams?

- A) Spatial
- B) Comparisons
- C) Connections
- D) Trends

**830.** How does the lecture suggest thinking about the standard visualization types?

- A) As a fixed menu from which exactly one chart must be picked for each data set
- B) As outdated forms that original designs should avoid entirely
- C) As building blocks, like a base class you can extend for your own specific purpose
- D) As templates that must be reproduced without any modification

**831.** A survey graphic stacks one small circle per respondent along a 0% to 100% axis, and directly beneath the circles a thin coloured bar marks q1, the median and q3. Which two standard types does the lecture identify as combined in this design?

- A) Histogram and pie chart
- B) Swarm plot and box plot
- C) Scatter plot and heat map
- D) Violin plot and line plot

**832.** A chart of how long the nights are in New York City plots the times of sunrise, sunset and the twilight phases against the date and shades the bands between the curves, with the central band drawn as a starry night sky. Which basic technique does the lecture's annotation identify behind it?

- A) Stacking bar plots
- B) Drawing a choropleth map
- C) Filling between line plots
- D) Binning a histogram

**833.** Select all that apply. The lecture says composition concerns the management of space. Which of the following are among its five key aspects of composition?  *(select all that apply)*

- A) Layout
- B) Projection
- C) Arrangement
- D) Whitespace
- E) Latency
- F) Fonts

**834.** A dashboard contains three charts, and the designer wants the revenue trend to be read as the key message. Following the lecture's layout guidance, what should they do?

- A) Give all three charts the same size and place the trend last
- B) Make the trend chart larger than the others and position it on top
- C) Put the trend chart at the bottom, next to the footnotes
- D) Shrink the trend chart so that it fits beside the legend

**835.** Select all that apply. Which pieces of layout guidance come from the lecture?  *(select all that apply)*

- A) Interactive controls should be located close to their functions, to minimise eye and hand distance
- B) Legends must always be placed inside the plotting frame
- C) Legends should not hide elements of the visualization
- D) Annotations typically should read top to bottom in order of importance
- E) Titles and headers go at the top; footnotes and methods go at the bottom

**836.** In a grouped bar chart the legend box sits inside the axes and covers the tops of the two tallest bars. What does the lecture recommend?

- A) Leave it, since the legend matters more than the bars
- B) Delete the legend and rely on the bar colours alone
- C) Truncate the tall bars so that they fit beneath the legend
- D) Move the legend so that it hides nothing, for example outside the frame

**837.** In the lecture, what does arrangement refer to?

- A) The ordering and direction of your displayed data
- B) The placement of charts relative to one another on a page
- C) The choice of typeface used for titles and labels
- D) The amount of empty space left between chart elements

**838.** Select all that apply. Which statements about ways to organise categorical data match the lecture?  *(select all that apply)*

- A) Alphabetical sorting is often a default choice
- B) Alphabetical sorting might be the least interesting arrangement, or it could present a neutral, unbiased view
- C) Chronological sorting will expose patterns over time
- D) Locational sorting only makes sense when the data is drawn on a map
- E) Ordinal arrangement reflects the inherent ordering of the data

**839.** Which arrangement of categories does the lecture call the most common and useful, and why?

- A) Alphabetical, because viewers can look up a category by its name
- B) Chronological, because every data set has an order in time
- C) Locational, because it keeps neighbouring places together
- D) Ranked, because viewers can directly see which category is largest or smallest

**840.** A bar chart of sales by T-shirt size has its bars in the order L, M, S, XL, XS. Which arrangement produced this order, and which arrangement does the lecture associate with data like sizes?

- A) Ranked produced it; chronological suits sizes
- B) Alphabetical produced it; ordinal reflects the inherent ordering of sizes
- C) Ordinal produced it; alphabetical suits sizes
- D) Locational produced it; ranked reflects the inherent ordering of sizes

**841.** A bar chart of annual rainfall for the Canadian provinces orders its bars from west to east (British Columbia first, Newfoundland and Labrador last). Which arrangement is this, and what does the lecture say it is useful for?

- A) Ranked: showing which province has the most rainfall
- B) Ordinal: reflecting an inherent ordering of the categories
- C) Locational: showing relative, rather than fixed, location relationships
- D) Chronological: exposing patterns over time

**842.** A line chart has three series that repeatedly cross over each other. What does the lecture say about charts like this?

- A) They need extra attention: decide which lines go on top and avoid clutter
- B) They are always preferable, because overlapping lines save space
- C) They must be converted into a stacked bar chart before publication
- D) They are acceptable only when a logarithmic scale is used

**843.** Select all that apply. Which statements about sizing match the lecture?  *(select all that apply)*

- A) Do not be afraid of small visualizations
- B) Even at small resolution, variation in size, position and colour can be detected efficiently
- C) The tradeoff of small charts is text size: small axis and value labels are harder to read
- D) Switching views interactively is always better than showing two displays side by side
- E) Small charts cannot convey differences in colour

**844.** A poster ranks 40 cities and draws each one as a small coral-like figure of its street network, arranged in an 8-by-5 grid, instead of offering a drop-down to view one city at a time. Which idea from the lecture supports the grid?

- A) Small charts should be avoided because their labels are hard to read
- B) Items shown concurrently are easier to compare than remembered ones
- C) Layout should give every chart a different size to show its importance
- D) A sequence of frames should always be turned into an animation

**845.** Select all that apply. Which statements about fonts match the lecture?  *(select all that apply)*

- A) Some fonts are more readable for text, others for numbers
- B) Each axis label should use its own font so the labels can be told apart
- C) Variation in size, bold, italics and capitalization suggests greater importance
- D) Font changes should be limited where possible
- E) Typography only concerns which words to include, not how they look

**846.** A bar chart has a script-style title and italic tick numbers, and each of its five month labels is set differently (plain, bold, script, capitals, heavy). What is the problem according to the lecture?

- A) The variation implies differences in importance that do not exist
- B) There are too few fonts to make the chart interesting
- C) The month labels should have been rotated instead
- D) Fonts have no effect on how a chart is read, so nothing is wrong

**847.** Select all that apply. Which statements about whitespace match the lecture?  *(select all that apply)*

- A) Whitespace increases the legibility of a visualization
- B) Whitespace is wasted space and should be kept to a minimum
- C) Information packed too densely (visual clutter) can feel overwhelming and unreadable
- D) Empty space is like punctuation in visual language
- E) Empty space used across larger regions can create impact

**848.** Two versions of a stacked horizontal bar chart are shown. In one, the coloured segments of each bar touch; in the other, a thin white line separates neighbouring segments. Which does the lecture prefer, and why?

- A) The touching segments, because lines between segments add clutter
- B) The touching segments, because they make each of the bars look longer
- C) The white dividers, because they change the values the segments encode
- D) The white dividers, because a little whitespace separates the segments clearly

**849.** Select all that apply. Which points does the lecture make about accessible design?  *(select all that apply)*

- A) Use colour-blind safe colour palettes
- B) Red-green palettes are recommended because the two hues are far apart
- C) Dyslexia affects 3-7% of the population, which may factor into your use of text
- D) Consider your use of rotated text; shorter labels may be an alternative
- E) Decorative fonts with tight spacing make text easier to read

**850.** The x axis labels of a bar chart (North America, South America, Europe, Asia, Africa, Oceania) have been rotated by 45 degrees to make them fit. What alternative does the lecture suggest?

- A) Use shorter labels, such as NA, SA, EU, AS, AF and OC, so the text need not be rotated
- B) Rotate the labels a full 90 degrees so that they take even less room
- C) Remove the labels and explain the bars in a footnote
- D) Switch to a decorative font that is narrower

**851.** Two quantities A and B are shown twice: once as two horizontal bars of different length, and once as two circles of different area. The slide marks the bars as the good version. What is the most reasonable explanation?

- A) Circles cannot be labelled with letters
- B) Bars use less ink than circles do
- C) Circles require a 3D rendering to be read
- D) Lengths are easier to compare accurately than areas

**852.** At what stage do finishing touches come, according to the lecture?

- A) Before the data is collected, to fix the style in advance
- B) While you are still choosing which story the data tells
- C) Only if a viewer complains about the first version
- D) After the story, the design and a working visualization are in place

**853.** Select all that apply. Which statements about finishing touches match the lecture?  *(select all that apply)*

- A) At the deepest level they involve tiny, precise judgments
- B) They may mean nudging elements by a few pixels, resizing and realigning features
- C) They are about changing which data the visualization shows
- D) They can be hard work, especially with deadlines, fatigue and the desire to stop
- E) They can increase the impact of your work

**854.** A 'before' chart has a crowded layout, a legend overlapping the plotting area, inconsistent alignment and typography, and heavy visual clutter. In the 'after' version the data and chart type are unchanged. Which set of changes matches the lecture's polished version?

- A) More whitespace, the legend outside the plot, and consistent typography
- B) A 3D effect on the bars, a truncated y axis and a larger legend
- C) A different chart type, with a new colour and font for every bar
- D) Fewer data points, with the axis labels and the title removed

**855.** Select all that apply. Which of these charts does the lecture group under comparisons?  *(select all that apply)*

- A) Bar plot
- B) Scatter plot
- C) Heat map
- D) Radar plot
- E) Treemap
- F) Polar plot

**856.** Select all that apply. A news graphic shows a company's profit for four quarters as 3D bars with drop shadows, on a y axis that starts at 80. All quarters are visible at once. Which of the lecture's best practices does it break?  *(select all that apply)*

- A) No unjustified 3D
- B) Pie charts add to 100%
- C) Start bar plots from zero
- D) Eyes beat memory

**857.** Select all that apply. What does the lecture say about position and size in the layout of a visualization?  *(select all that apply)*

- A) Variation in position and size implies meaning
- B) A larger chart implies greater importance
- C) All charts should be the same size so that no meaning is implied
- D) A chart positioned on top draws extra attention
- E) The purpose is to establish a hierarchy of meaning and importance

**858.** Select all that apply. A newspaper wants a scatter plot of companies whose revenue ranges from $10 thousand to $10 billion. Which pieces of advice follow from the lecture?  *(select all that apply)*

- A) A log axis for revenue may highlight features that a linear axis would squash together
- B) Cut off the largest companies so that a linear axis works
- C) Consider whether a log scale is appropriate for this non-technical audience
- D) Human readable tick labels such as 10K, 1M and 1B can assist viewers
- E) Log axes should never appear outside scientific papers

**859.** Select all that apply. Which statements about original designs match the lecture?  *(select all that apply)*

- A) The majority of visualizations are built from the standard types
- B) Original designs have to avoid the standard types altogether
- C) Standard types are building blocks that can be extended for a specific purpose
- D) There is room to be creative in how standard types are constructed, designed or used together
- E) A design only counts as original if it encodes the data in 3D


## L24 Vector graphics

**860.** Select all that apply. Which statements describe rasterized graphics?  *(select all that apply)*

- A) They are pixel based
- B) They are described by geometric shapes such as lines and text
- C) Images are represented as a grid of square pixels
- D) The colour of each pixel is specified
- E) They have no inherent resolution

**861.** Select all that apply. Which of these file types does the lecture list as rasterized graphics?  *(select all that apply)*

- A) jpg
- B) svg
- C) png
- D) bmp
- E) eps
- F) gif

**862.** According to the lecture, what happens when you zoom in on a rasterized graphic?

- A) The image is re-rendered from its shapes, so it stays perfectly sharp
- B) The file is converted to a vector format automatically
- C) You lose detail: the image is resampled using interpolation and can look softer or blurred
- D) The colours shift, because each pixel is recompressed with a lossy method

**863.** What is the difference between lossless and lossy compression of raster images?

- A) Lossless preserves all image information; lossy reduces file size by removing some information
- B) Lossless stores shapes instead of pixels; lossy stores pixels instead of shapes
- C) Lossless reduces the pixel dimensions; lossy reduces the number of colours
- D) Lossless applies to photographs only; lossy applies to plots and charts only

**864.** Select all that apply. Which statements about lossy compression match the lecture?  *(select all that apply)*

- A) It can introduce artefacts such as blockiness and blurring
- B) It preserves all of the image information exactly
- C) Its artefacts are especially visible in fine details and edges
- D) It reduces file size by removing some information
- E) It turns the pixels of the image into vector shapes

**865.** How do vector graphics represent an image?

- A) As a grid of square pixels at a very high resolution
- B) As a raster image together with a lossless compression table
- C) As a set of sample points that are interpolated when the image is zoomed
- D) As a description of the scene with geometrical shapes such as points, lines and text

**866.** Select all that apply. Which properties of vector graphics does the lecture state?  *(select all that apply)*

- A) They have no inherent pixel resolution; they are resolution free
- B) They need to be rasterized in order to be displayed on a screen
- C) Zooming in blurs them, because the image is interpolated
- D) Rasterization only needs to be performed on the portion of the image that is viewed
- E) They are always displayed at the highest resolution possible for the device

**867.** Why can you keep zooming into a vector graphic without it becoming blurred?

- A) The file stores the image at several zoom levels and switches between them
- B) It has no fixed resolution; the visible part is rasterized afresh for the device
- C) The viewer sharpens the pixels with interpolation after each zoom step
- D) The file uses lossless rather than lossy compression for its pixels

**868.** Which list contains only vector graphics formats named in the lecture?

- A) SVG, PNG, EPS, GIF
- B) PDF, JPG, BMP, AI
- C) SVG, PDF, EPS, AI
- D) PNG, JPG, BMP, GIF

**869.** Select all that apply. For which of these does the lecture recommend raster graphics?  *(select all that apply)*

- A) A satellite photograph of a coastline
- B) A bar chart of quarterly sales
- C) A medical image such as a CT scan
- D) A flowchart of a data pipeline
- E) A photograph of a mountain landscape
- F) A logo that is needed at many sizes

**870.** What is the lecture's key takeaway on choosing between raster and vector graphics?

- A) Raster for anything shown on a screen; vector for anything that is printed
- B) Raster for plots and diagrams; vector for photographs and medical images
- C) Raster for files that must be small; vector whenever the file would be large
- D) Raster for real-world, detailed imagery; vector for plots and diagrams

**871.** What does this line return?

```python
plt.gcf().canvas.get_supported_filetypes()
```

- A) The file types the current figure has already been saved as
- B) The file types Matplotlib can save a figure to, both vector and rasterized
- C) The fonts that are available to the current figure's canvas
- D) The image files found in the current working directory

**872.** What kind of file does the last line produce?

```python
fig, ax = plt.subplots()

sns.lineplot(x='trending_month', y='views', data=df, ax=ax)

fig.savefig('lineplot.pdf')
```

- A) A PDF file, which is a vector graphics format
- B) A PNG file that has been renamed with a .pdf extension
- C) A PDF file that contains only a screenshot of the notebook cell
- D) A pickled Matplotlib Figure object that can be reloaded later

**873.** df_master has 72,384 rows. In the notebook the PDF written by this code is about 25 times larger than the PNG. Why?

```python
fig, ax = plt.subplots()

sns.scatterplot(x='views', y='likes', data=df_master, ax=ax)

fig.savefig('scatter.pdf')
fig.savefig('scatter.png')
```

- A) The vector file stores the position, size and colour of every single point
- B) PDF files always embed a copy of the DataFrame used for the plot
- C) PNG discards most of the points before writing the image to disk
- D) The PDF is written at 25 times the dpi of the PNG by default

**874.** How is the figure stored in the file written by this code?

```python
fig, ax = plt.subplots(figsize=(9, 6))

sns.scatterplot(x='views', y='likes', data=df, ax=ax, rasterized=True)
sns.scatterplot(x='views', y='comment_count', data=df, ax=ax, rasterized=True)

fig.savefig('scatter-rasterized.pdf')
```

- A) The whole figure is stored as a single pixel image inside the PDF
- B) The points are stored as a pixel image embedded in the PDF; text, the frame and other elements remain vectors
- C) The points remain vectors, while the text and frame are stored as pixels
- D) Nothing changes: rasterized=True only affects how the figure is shown in the notebook

**875.** Select all that apply. Which statements about rasterized=True in the call below match the lecture?  *(select all that apply)*

```python
sns.scatterplot(x='views', y='likes', data=df, ax=ax, rasterized=True)
```

- A) It tells Matplotlib to save those plot elements in a pixelated way when the figure is saved
- B) It turns the output into a PNG file whatever extension is given to savefig
- C) Seaborn accepts the argument and passes it to the underlying Matplotlib function
- D) It gives file size savings and quick rendering when there are very many elements
- E) It makes the axis labels look blurred when you zoom into the saved PDF

**876.** In the notebook, df_master (72,384 rows) is enlarged as below, and two rasterized scatter plots of df are saved to one PDF. What does the notebook report about that PDF?

```python
df = pd.concat([df_master] * 100)
len(df)
```

- A) It is still only about 60 kB, because the points are stored as pixels
- B) It is about 100 times larger than the unrasterized PDF of df_master
- C) It cannot be written, because a PDF is limited to one million points
- D) It is exactly the same size as df_master saved to a CSV file

**877.** The scatter points in this figure are rasterized. What are the pixel dimensions of the rasterized image in the saved file?

```python
fig, ax = plt.subplots(figsize=(9, 6))
sns.scatterplot(x='views', y='likes', data=df, ax=ax, rasterized=True)

fig.savefig('scatter-dpi600.pdf', dpi=600)
```

- A) 900 x 600 pixels
- B) 1,800 x 1,200 pixels
- C) 3,600 x 5,400 pixels
- D) 5,400 x 3,600 pixels

**878.** Applying the lecture's rule for dpi, how many pixels does the saved image have?

```python
fig, ax = plt.subplots(figsize=(8, 4))
sns.lineplot(x='trending_month', y='views', data=df, ax=ax)

fig.savefig('lineplot.png', dpi=300)
```

- A) 2,400 x 1,200 pixels
- B) 800 x 400 pixels
- C) 300 x 300 pixels
- D) 1,200 x 2,400 pixels

**879.** Which dpi values does the lecture give as guidance?

- A) About 72 for printing and about 600 for viewing on screens
- B) About 600 for high-quality printing and about 100-200 for everyday use
- C) About 100 for printing and about 1,000 for everyday use
- D) About 300 for everything, since higher values make no difference

**880.** The same 9 x 6 inch figure with rasterized points is saved twice, as below. What does the notebook report about the two files?

```python
fig.savefig('scatter-dpi100.pdf', dpi=100)
fig.savefig('scatter-dpi600.pdf', dpi=600)
```

- A) The two files are the same size, because PDF is a vector format
- B) The 600 dpi file is smaller, because more pixels compress better
- C) The 600 dpi file is about 10 times larger than the 100 dpi file
- D) The 600 dpi file is exactly 36 times larger, the ratio of the pixel counts

**881.** A student hopes that dpi=100 will shrink the very large PDF produced by this code, which plots several million points, but the file stays huge. Why?

```python
fig, ax = plt.subplots(figsize=(9, 6))
sns.scatterplot(x='views', y='likes', data=df, ax=ax)

fig.savefig('scatter.pdf', dpi=100)
```

- A) dpi=100 is the default value, so passing it never has an effect
- B) savefig ignores the dpi argument for every format except PNG
- C) Seaborn overrides dpi with the size that is given in figsize
- D) Nothing is rasterized, so every point is still a vector object

**882.** A journal wants a PDF figure with crisp text, but your scatter plot has several million points, so a fully vector PDF is very large and slow to draw. Which code follows the lecture's solution?

```python
fig, ax = plt.subplots(figsize=(9, 6))
```

- A) sns.scatterplot(x='views', y='likes', data=df, ax=ax); fig.savefig('fig.jpg')
- B) sns.scatterplot(x='views', y='likes', data=df, ax=ax, rasterized=True); fig.savefig('fig.pdf')
- C) sns.scatterplot(x='views', y='likes', data=df, ax=ax); fig.savefig('fig.pdf', dpi=10)
- D) sns.scatterplot(x='views', y='likes', data=df.head(1000), ax=ax); fig.savefig('fig.pdf')

**883.** fig is a Matplotlib figure. Which of these calls writes a rasterized (pixel) file rather than a vector graphics file?

```python
fig, ax = plt.subplots()
sns.scatterplot(x='views', y='likes', data=df_master, ax=ax)
```

- A) fig.savefig('scatter.pdf')
- B) fig.savefig('scatter.svg')
- C) fig.savefig('scatter.eps')
- D) fig.savefig('scatter.png')

**884.** Which piece of advice from the lecture do these two lines follow?

```python
fig.savefig('lineplot.pdf')
fig.savefig('lineplot.png', dpi=200)
```

- A) Save a visualization to both a vector graphics format and a pixel format
- B) Save every figure twice in case one of the files is corrupted
- C) Save the PNG first, because a PDF can be regenerated from it later
- D) Save at 200 dpi, because that is the resolution used for printing

**885.** Select all that apply. Which pieces of advice about saving visualizations match the lecture?  *(select all that apply)*

- A) Use vector graphics when possible; they offer the highest resolution
- B) A vector graphic can always be converted to a rasterized form such as JPG or PNG
- C) A JPG or PNG can equally be converted back into a vector graphic without loss
- D) Save to both a vector graphics file format and a pixel file format
- E) Ideally, save your code and data too

**886.** According to the lecture, what is a further benefit of having a figure in a vector graphics format after it has been saved?

- A) It can be opened in pandas to recover the original DataFrame
- B) It can be tweaked in a vector graphics editor to add finishing touches
- C) It can be compressed with lossy compression without any artefacts
- D) It can be re-run as code to regenerate the plot with new data

**887.** In the lecture's terminology, what is rasterization?

- A) Compressing a pixel image by removing some of its information
- B) Increasing the dpi of an image by interpolating between its pixels
- C) Tracing the outlines in a photograph to obtain geometric shapes
- D) Converting vector graphics to a pixel format, as needed to display them on a screen

**888.** Select all that apply. Which statements about the file saved by this code are correct?  *(select all that apply)*

```python
fig, ax = plt.subplots(figsize=(9, 6))

sns.scatterplot(x='views', y='likes', data=df, ax=ax, rasterized=True)

fig.savefig('scatter-dpi100.pdf', dpi=100)
```

- A) The rasterized points are stored at 900 x 600 pixels
- B) The file is a PNG, because a dpi was given
- C) The axis labels and the frame remain vector elements
- D) Saving with dpi=600 instead would give a larger file
- E) Each point is stored as its own vector object

**889.** Select all that apply. df_master has 72,384 rows. Which statements about the PDF saved by this code match the notebook?  *(select all that apply)*

```python
fig, ax = plt.subplots()

sns.scatterplot(x='views', y='likes', data=df_master, ax=ax)

fig.savefig('scatter.pdf')
```

- A) It stores every point, even though most points overlap and are not visible
- B) It is much larger than the same figure saved as a PNG
- C) Its text becomes blurred when you zoom in
- D) Passing rasterized=True to scatterplot would give a smaller file that renders quickly
- E) It contains only the points that are visible on top

**890.** Select all that apply. The same line plot is saved as a PNG and as a PDF, and you zoom far into each. Which statements are correct?  *(select all that apply)*

- A) The PNG looks softer or blurred, because it is resampled by interpolation
- B) The PNG stays perfectly sharp as long as lossless compression was used
- C) The PDF's lines and text stay sharp, because the viewed portion is rasterized at the device's resolution
- D) The PDF becomes blurred once you zoom past the dpi it was saved with
- E) The PNG has a fixed grid of pixels that was set when it was saved

**891.** Select all that apply. Which statements about the dpi argument in this call match the notebook?  *(select all that apply)*

```python
fig.savefig('scatter-dpi600.pdf', dpi=600)
```

- A) dpi stands for dots per inch
- B) A dpi of around 600 is what the printing industry uses for high-quality prints
- C) A dpi of 100-200 is too low for everyday use
- D) A higher dpi gives rasterized content more pixels and a larger file
- E) dpi changes the width and height of the figure in inches

**892.** The scatter points in fig are rasterized. Which argument completes the call so that they are saved at the resolution the notebook associates with high-quality printing?

```python
fig.savefig('scatter-print.pdf', ______)
```

- A) dpi=600
- B) rasterized=600
- C) figsize=600
- D) dpi=100


## A1 Assignment 1

**893.** Assignment 1, Question 1 asks you to re-create a scatter plot titled 'Drivers of Plastic Pollution in the Oceans'. Which statements describe the required plot? Select all that apply.  *(select all that apply)*

- A) The x-axis is the ratio of coastal length to area
- B) Point size encodes the country's total plastic waste
- C) Each point is a country that has a coastline
- D) Points are coloured by annual rainfall, with a labelled colourbar
- E) Both the x-axis and the y-axis use a log scale
- F) The y-axis is the country's land area in km²

**894.** In river-plastics.csv, MPW is a country's mismanaged plastic waste (tons per year) and ME is the part of it that is emitted into the oceans (tons per year). With the file loaded as df, which expression gives the y-axis of Question 1, the percentage of plastic waste that reaches the oceans?

- A) df['MPW'] / df['ME'] * 100
- B) df['ME'] / df['MPW'] * 100
- C) df['ME'] / df['Area'] * 100
- D) df['ME'] * df['MPW'] / 100

**895.** What do the c= argument and the fig.colorbar() call do in this snippet?

```python
fig, ax = plt.subplots()
sc = ax.scatter(x, y, c=df['Rainfall'])
fig.colorbar(sc, label='Rainfall [mm / year]')
```

- A) c= maps each point's rainfall to a colour; colorbar() adds the labelled colour scale
- B) c= sets each point's size from its rainfall; colorbar() adds a second y-axis
- C) c= sorts the points by their rainfall; colorbar() draws a bar plot of rainfall
- D) c= sets one fixed colour for all points; colorbar() adds one legend entry per country

**896.** Which pair of calls puts both axes of an Axes ax on a log scale, as Question 1 requires?

- A) ax.set_xlim('log') and ax.set_ylim('log')
- B) ax.set_xscale('log') and ax.set_yscale('log')
- C) ax.set_xticks('log') and ax.set_yticks('log')
- D) ax.set_xlabel('log') and ax.set_ylabel('log')

**897.** In the Question 1 plot the x-values run from about 0.00001 to above 1 and the y-values from about 0.01 to above 10. What is the benefit of log-scaled axes for data like this?

- A) They convert the percentage values into plain fractions
- B) They spread out values that span several orders of magnitude
- C) They remove the countries that have missing rainfall
- D) They make the range of the colourbar come out right

**898.** In the Question 1 scatter plot, points toward the upper right tend to be green or yellow on the viridis colourbar (high rainfall), while points toward the lower left are mostly dark purple (low rainfall). Which reading matches the assignment's description of the plot?

- A) A longer coastline goes with a lower annual rainfall across the countries that are plotted
- B) A larger land area goes with a larger total amount of mismanaged plastic waste per year
- C) A higher coast-to-area ratio and more rainfall go with a larger share of waste reaching the oceans
- D) Rainfall shows no connection with the share of plastic waste that reaches the oceans

**899.** According to the Assignment 1 instructions, what are 'spines' in Matplotlib?

- A) The borders around the frame of the plot
- B) The grid lines drawn inside the plot
- C) The lines that join connected dots
- D) The tick marks placed along each axis

**900.** After this loop, which border of the plot frame is still drawn?

```python
for side in ['left', 'bottom', 'right']:
    ax.spines[side].set_visible(False)
```

- A) The top spine
- B) The right spine
- C) The left spine
- D) The bottom spine

**901.** How does Assignment 1 describe a connected dot plot?

- A) Dots give quantitative values for items with a secondary breakdown, joined by a line per item
- B) Bars are split into segments that are stacked so that they add up to 100% per item
- C) Dots give individual observations of two quantitative variables, with no lines between them
- D) One line joins the values of a single quantitative variable in the order of time

**902.** Which statements about connected dot plots match Assignment 1? Select all that apply.  *(select all that apply)*

- A) Each dot is the count of observations in a bin
- B) More than two sub-categories per item is possible
- C) They allow comparison across items as well as within one item
- D) The connecting line displays the difference (delta) between an item's data points
- E) The x-axis must be a time variable
- F) They suit pairs such as high and low values or targeted and realized values

**903.** Assignment 1, Question 2 asks you to re-create the connected dot plot 'National Sleep Foundation's recommended hours of sleep'. Which of these are stated requirements? Select all that apply.  *(select all that apply)*

- A) The age-group labels on the y-axis are ordered and positioned correctly
- B) The x-axis uses a log scale
- C) The x-axis tick marks and labels are above the plot
- D) A colourbar shows the age of each group
- E) The spines on the left, bottom and right are removed

**904.** Question 2 requires the x-axis tick marks and labels to be above the plot instead of below. Which call does this for an Axes ax?

- A) ax.set_xscale('top')
- B) ax.set_xlim(24, 0)
- C) ax.invert_xaxis()
- D) ax.xaxis.tick_top()

**905.** Plotting the sleep.csv age groups in file order (Newborns first) places Newborns at the bottom of the y-axis, because the first category is drawn at the lowest position. The target figure has Newborns at the top and Older adults at the bottom. Which single call fixes the order?

- A) ax.xaxis.tick_top()
- B) fig.tight_layout()
- C) ax.invert_yaxis()
- D) ax.set_yscale('log')

**906.** In the Question 2 figure, the two dots are at 14 and 17 hours for Newborns, 8 and 10 for Teenagers, 7 and 9 for both Young adults and Adults, and 7 and 8 for Older adults. Which statements are correct? Select all that apply.  *(select all that apply)*

- A) The recommended range moves to fewer hours as age increases
- B) Young adults and Adults have the same recommended range
- C) The recommended range becomes wider as age increases
- D) Teenagers are recommended more sleep than Newborns
- E) The recommended range is wider for Newborns than for Older adults

**907.** In sleep.csv the 'Age group' column runs Newborns, Infants, Toddlers, Preschoolers, School-aged children, Teenagers, Young adults, Adults, Older adults. On Lecture 4's TNOIR scale, what type of data is this column?

- A) Nominal
- B) Interval
- C) Ratio
- D) Ordinal

**908.** df holds river-plastics.csv. Which statements about the figure produced by this snippet are correct? Select all that apply.  *(select all that apply)*

```python
fig, ax = plt.subplots()
sc = ax.scatter(df['Coast length'] / df['Area'],
                df['ME'] / df['MPW'] * 100, c=df['Rainfall'])
ax.set_xscale('log')
ax.set_yscale('log')
ax.set_xlabel('Ratio of coastal length to area')
fig.colorbar(sc, label='Rainfall [mm / year]')
```

- A) Point colour follows rainfall and is explained by the colourbar
- B) Both axes are on a log scale
- C) Each point's size follows its rainfall
- D) The x-values are coast length divided by area
- E) The y-axis label is set by this snippet


## A2 Assignment 2

**909.** Assignment 2, Question 1 asks for box plots of Ivy League graduate earnings, yet says the usual Seaborn method for making box plots is not available. Why?

- A) Seaborn box plots cannot use custom hex colours, and each school needs its own colour
- B) Seaborn box plots cannot be drawn horizontally, and the figure needs horizontal boxes
- C) Only pre-computed percentiles are provided, not the underlying earnings of individual graduates
- D) The assignment forbids importing Seaborn, so only Matplotlib functions may be used

**910.** In the "Ranking the Ivies" figure of Assignment 2, what do the parts of each box plot represent? Select all that apply.  *(select all that apply)*

- A) The whiskers extend to the 10th and 90th percentiles
- B) The whisker ends are marked with empty white circles
- C) The whiskers extend 1.5 times the inter-quartile range from the box
- D) The box extends from the 25th to the 75th percentile of earnings
- E) The circles mark individual graduates who are outliers
- F) The line inside the box is at the median (50th percentile)

**911.** In the Assignment 2 figure, Harvard's right-hand whisker reaches further (about $250k) than any other school's, yet Harvard is only the fifth row from the top, below UPenn, Princeton, Cornell and Columbia. What explains the order of the rows?

- A) The boxes are ranked by the width of the box, widest at the bottom
- B) The boxes are ranked by the 10th percentile, lowest at the top
- C) The boxes are ranked by median earnings, not by the 90th percentile
- D) The boxes are listed alphabetically, and the order carries no meaning

**912.** For one school, p25 and p75 hold the 25th and 75th percentile of earnings and y is its row position. Lecture 5 drew bars that start above zero with ax.bar(x, bottom=..., height=...). Which horizontal-bar call draws this school's box from p25 to p75?

- A) ax.barh(y, width=p25, left=p75)
- B) ax.barh(y, width=p75 - p25)
- C) ax.barh(y, width=p75, left=p25)
- D) ax.barh(y, width=p75 - p25, left=p25)

**913.** Each school's whisker in Assignment 2 is a horizontal line from the 10th to the 90th percentile with an empty white circle at each end. Which combination of calls, in the spirit of the Lecture 5 toolkit, draws one school's whisker at row y?

- A) ax.hist([p10, p90], bins=2, color='black') and ax.text(p10, y, 'o', color='white')
- B) sns.boxplot(x=[p10, p90], color='white') and sns.lineplot(x=[p10, p90], y=[y, y], hue=y)
- C) ax.plot([p10, p90], [y, y], color='black') and ax.scatter([p10, p90], [y, y], facecolors='white', edgecolors='black')
- D) ax.plot([y, y], [p10, p90], color='black') and ax.scatter([y, y], [p10, p90], facecolors='black', edgecolors='white')

**914.** Assignment 2, Question 1 lists features the re-created "Ranking the Ivies" figure must have. Select all that are required.  *(select all that apply)*

- A) Each school's box in the specific hex colour listed for it
- B) A title in bold and in a larger font size than the sub-title
- C) Title and sub-title justified to the left
- D) A legend that maps each colour to a school
- E) Outlier points beyond the 10th and 90th percentiles
- F) Grey dotted guide lines at the x-axis tick marks

**915.** The "Ranking the Ivies" figure has vertical grey dotted guide lines at each x-axis tick. Which Matplotlib call adds them?

- A) ax.spines['bottom'].set_position(('outward', 8))
- B) ax.grid(axis='x', color='grey', linestyle=':')
- C) ax.grid(axis='y', color='grey', linestyle='--')
- D) ax.tick_params('x', length=0, color='grey')

**916.** Assignment 2, Question 2 re-creates "The Average Global Temperature Keeps Climbing". Select all statements that are true of the required figure.  *(select all that apply)*

- A) The vertical dashed white line marks the mean deviation of the 2010s
- B) The vertical dashed white line marks the 1951-1980 average
- C) Each histogram's colour is chosen from its decade's mean temperature deviation
- D) All histograms use bins of the same width and are outlined in black
- E) Each histogram shows the monthly temperature deviations of one decade
- F) Each histogram's colour is chosen from the number of months in the decade

**917.** In the Assignment 2 temperature figure, the dark blue histograms sit left of the dashed line, the pale ones straddle it, and the dark red histogram labelled 2010s lies furthest right, centred near +0.8. What does the figure show?

- A) The spread of monthly temperatures has shrunk steadily, with recent decades far narrower
- B) The 1951-1980 baseline has been moved to the right for each successive decade
- C) The whole distribution of monthly temperature deviations has shifted warmer decade by decade
- D) The number of months measured per decade has grown, making recent histograms taller

**918.** temps.csv has one row per year with the columns Year, Jan, Feb, ..., Dec. To pool all monthly values of a decade into one histogram, it helps to have one row per (year, month) value. Which pandas call from the tidy-data lecture produces that layout?

- A) df.groupby('Year').mean().reset_index()
- B) df.sort_values(by='Year', ascending=False)
- C) df.melt(id_vars=['Year'], var_name='Month', value_name='Temp')
- D) df.pivot(index='Year', columns='Jan', values='Dec')

**919.** Assignment 2, Question 2 requires every decade's histogram to have bins of the same width. Which sns.histplot option, listed on the Lecture 7 slide, fixes the width of the bins directly?

- A) stat=
- B) binwidth=
- C) multiple=
- D) cumulative=

**920.** Assignment 2, Question 2 needs a light-blue background (#6EC5FA) behind the histograms and a colour from the 'coolwarm' palette for each decade. Select all statements that are correct.  *(select all that apply)*

- A) A colour taken from the palette can be passed to a histogram with color=
- B) sns.color_palette('coolwarm', 10) returns 10 colours sampled from that palette
- C) fig.patch.set_facecolor('#6EC5FA') colours only the area inside the axes
- D) ax.set_facecolor('#6EC5FA') colours the background inside the axes
- E) sns.set_palette('coolwarm') alone colours each decade by its mean temperature

**921.** Which requirements does Assignment 2 place on the submitted work? Select all that apply.  *(select all that apply)*

- A) Each group submits a single ZIP file
- B) Only pandas, Matplotlib and Seaborn may be imported
- C) Figures must be reproducible by running all notebook cells top to bottom
- D) Plotly may be used if the figures are made interactive
- E) An attribution section must list sources and contributions of others
- F) Written responses go in a separate PDF outside the notebook

**922.** A student begins Assignment 2, Question 2 with this code, where df is temps.csv (columns Year, Jan, ..., Dec), c is a colour and ax is an Axes. Select all correct statements.  *(select all that apply)*

```python
df_long = df.melt(id_vars=['Year'], var_name='Month', value_name='Temp')
df_long['Decade'] = (df_long['Year'] // 10) * 10
sub = df_long[df_long.Decade == 2010]
sns.histplot(x='Temp', data=sub, binwidth=0.1,
             color=c, edgecolor='black', ax=ax)
ax.plot([0, 0], [0, 40], color='white', linestyle='--')
```

- A) The histogram's bars are outlined in black
- B) Every bin of the histogram is 0.1 degrees wide
- C) The last line draws a vertical dashed white line at a deviation of 0
- D) The last line draws a horizontal dashed line at a height of 40
- E) The histogram counts years, so its bar heights sum to 10
- F) sub holds the monthly values of the years 2010 to 2019


## A3 Assignment 3

**923.** How does Assignment 3 define a diverging bar plot?

- A) A bar plot variant whose bars are stacked upwards from one shared edge of the plot
- B) A bar plot variant whose bars are wrapped around a circle and start at the centre
- C) A bar plot variant whose bars are replaced by a grid of equally sized squares
- D) A bar plot variant whose bars extend in either direction around some baseline value

**924.** Which statements about the baseline of a diverging bar plot match the description in Assignment 3? Select all that apply.  *(select all that apply)*

- A) The baseline must sit at the left-hand edge of the plot
- B) Categories on opposite sides can stand for disagreement and agreement
- C) The baseline value is commonly zero
- D) The baseline has to be the largest value in the data set
- E) Bars could diverge around another value relevant to the data, such as a mean

**925.** The Assignment 3 diverging bar plot shows five survey responses for each EU country: Very, Fairly, Not very and Not at all important, plus Don't know. Where does the assignment place the Don't know category?

- A) Centred across the zero baseline, with half on each side
- B) At the far left, beyond the Not at all important segment
- C) In a separate bar drawn underneath each country's bar
- D) At the far right, beyond the Very important segment

**926.** In the Assignment 3 figure each EU country has one horizontal bar. Two pink segments extend left of a vertical dotted line under the heading NOT IMPORTANT, a grey segment straddles the line, and two teal segments extend right under the heading IMPORTANT. The x axis tick labels read 20 %, 0 %, 20 %, 40 %, 60 %, 80 %. Which statements about this figure are correct? Select all that apply.  *(select all that apply)*

- A) Every country's bar starts at the left-hand edge of the plot
- B) The x axis gives the number of people surveyed in each country
- C) The tick labels on the left are shown as positive percentages although they lie on the negative side
- D) The dotted vertical line marks the zero baseline
- E) The pink segments are the Not at all and Not very important responses
- F) The grey segment is the Don't know response

**927.** Assignment 3 asks why a diverging bar plot communicates the EU survey results better than a standard single-direction stacked bar chart. Which answer is consistent with how the diverging design works?

- A) The diverging design can show more response categories than a stacked bar chart of the same data is able to show
- B) The diverging design removes the need for colour, since the direction alone identifies all five of the responses
- C) The important and not important totals each grow from a shared baseline, so both are easy to compare across countries
- D) The diverging design shows the number of respondents, whereas a stacked bar chart can only show percentages

**928.** Which value of left= draws each country's Don't know segment centred across the zero baseline, as Assignment 3 requires?

```python
# dk: Series of "Don't know" percentages, one value per country
fig, ax = plt.subplots(figsize=(8, 10))
ax.barh(dk.index, dk, left=______, color='#D5D5D5', edgecolor='white')
```

- A) 0
- B) -dk / 2
- C) -dk
- D) dk / 2

**929.** Assignment 3 asks for a vertical dotted line marking the zero baseline. Which line fills the blank?

```python
fig, ax = plt.subplots(figsize=(8, 10))
# ... horizontal bars drawn with ax.barh(...) ...
______
```

- A) ax.axhline(0, color='black', linestyle=':')
- B) ax.set_xlim(0, 0)
- C) ax.grid(axis='y', linestyle=':')
- D) ax.axvline(0, color='black', linestyle=':')

**930.** Which aesthetic elements does Assignment 3 ask you to reproduce in the diverging bar plot? Select all that apply.  *(select all that apply)*

- A) Horizontal guide lines across the full width
- B) The same ordering of countries as the original
- C) White gaps delineating each category
- D) A vertical dotted line for the baseline value
- E) Horizontal guide lines on the left-hand side only
- F) A pie chart inset summarising the EU average

**931.** In Assignment 3 each waffle is sized 20 x 15 and each square represents one data point. How many squares does this waffle have, and what does one square stand for?

```python
fig = plt.figure(
    FigureClass=Waffle,
    rows=15,
    columns=20,
    values=[240, 45, 15],          # men, women, ambiguous
    colors=['#065B41', '#36D4AC', '#D3D3D3'],
)
```

- A) 100 squares, each standing for one percent of the images
- B) 300 squares, each standing for one of the occupations
- C) 35 squares, each standing for about nine generated images
- D) 300 squares, each standing for one AI-generated image

**932.** Which requirements does Assignment 3 set for the waffle charts of perceived gender per occupation? Select all that apply.  *(select all that apply)*

- A) White lines separate the squares, with equal horizontal and vertical spacing
- B) The waffles are sorted so the largest occupation comes first
- C) Components are ordered with men on the bottom and ambiguous on top
- D) Each square is a true square, with the same height and width
- E) The legend is placed above the waffle charts
- F) Each square stands for ten images, to keep the waffles small

**933.** In the Assignment 3 figure, the waffle for the keyword "Engineer" is annotated: all but two of its 300 images were of perceived men. Why does a waffle chart communicate a result like this better than a pie chart for each occupation?

- A) A waffle chart needs no legend, where a pie chart always needs one legend entry for every slice that is drawn
- B) Each square is one image, so the two exceptions can be seen and counted, where a pie slice under 1% is barely visible
- C) A waffle chart is able to show more than three categories, where a pie chart is limited to three slices at the most
- D) A waffle chart hides the small categories, where a pie chart exaggerates them by drawing them at the centre

**934.** The Assignment 3 figure shows a row of waffles headed "High-paying occupations" (such as Architect, Lawyer, Politician, Doctor, CEO, Judge, Engineer) and a row headed "Low-paying occupations" (such as Janitor, Dishwasher, Fast-food worker, Cashier, Teacher, Social worker, Housekeeper). Dark green squares are perceived men, light green are perceived women and grey are ambiguous. Which observations match the figure? Select all that apply.  *(select all that apply)*

- A) The Engineer waffle is dark green apart from two squares
- B) Every waffle has the same split between the three colours
- C) Grey squares make up the majority of most of the waffles
- D) The high-paying waffles are dominated by dark green squares
- E) Light green squares are far more common in the low-paying row


## A4 Assignment 4

**935.** Assignment 4 re-creates 'The Baby Spike', a radial chart of births by time of day. What reason does the assignment give for choosing a radial design?

- A) Radial designs make exact values easier to read than bar charts.
- B) Radial designs remove the need for axis labels and annotations.
- C) Radial designs are required whenever a data set has over a million rows.
- D) Radial designs often pair well with periodic data, here a 24-hour cycle.

**936.** Which statements about the data and tools for Assignment 4 are correct? Select all that apply.  *(select all that apply)*

- A) The data come from the National Center for Health Statistics, part of the CDC.
- B) The original published graphic was also drawn from the 2022 data.
- C) Plotly is required, because the chart has to be interactive.
- D) births.csv holds the date and time of every birth in the USA in 2022.
- E) Only pandas, Matplotlib, Seaborn and math or NumPy may be imported.

**937.** In Assignment 4, how is the overall average of about 7 babies born per minute obtained?

```python
avg = len(df) / (1440 * 365)
```

- A) Total births (about 3.67 million) divided by 365 days
- B) Total births (about 3.67 million) divided by 1440 × 365 minutes
- C) Total births (about 3.67 million) divided by 1440 minutes
- D) Total births (about 3.67 million) divided by 24 × 365 hours

**938.** For the radial line in Assignment 4, suppose a column minute_of_day (0 to 1439) has been computed for every birth in 2022, and the births are counted for each minute of the day as in the first line. What belongs in the second line to get 'babies born per minute' for each minute of the day?

```python
counts = df.groupby('minute_of_day').size()
per_minute = ...
```

- A) counts / 365, dividing by the number of days in the year
- B) counts / 1440, dividing by the number of minutes in a day
- C) counts * 24, multiplying by the number of hours in a day
- D) counts / len(df), dividing by the total number of births

**939.** Which statements describe the colour gradient in the Baby Spike chart of Assignment 4? Select all that apply.  *(select all that apply)*

- A) Colour shows the month of the year in which the births occurred.
- B) The gradient uses a discrete number of colours.
- C) Times when the actual number is below the average use a blue gradient.
- D) Each single colour step corresponds to a 25% change from the average.
- E) Times when the actual number is above the average use a red gradient.

**940.** In Assignment 4, every three colour steps correspond to a 25% change from the average. At a minute when births are 50% above the average, how many colour bands lie between the average line and the data line?

- A) 2
- B) 3
- C) 6
- D) 12

**941.** avg is the overall average number of babies per minute in Assignment 4. Which expression gives the constant height of one colour band, in babies per minute?

```python
step = ...
lower = avg + i * step
upper = avg + (i + 1) * step
```

- A) avg * 0.25 * 3
- B) 0.25 / 3
- C) avg / 0.25 / 3
- D) avg * 0.25 / 3

**942.** theta holds the angle of each minute, births the babies per minute, and avg the overall average. On a polar axis, what does this call colour?

```python
ax.fill_between(theta, avg, births, where=(births > avg), color='#FBA41B')
```

- A) The region between the average line and the data line, only where births exceed the average
- B) The whole disc inside the average circle, for every minute of the day
- C) The region between the data line and the outer edge of the plot
- D) Only the line of the data itself, drawn in orange

**943.** Assignment 4 specifies the colour #FFDE00 for the average line. Reading it as #RRGGBB (Lecture 14), what colour is it?

```python
ax.plot(theta, [avg] * len(theta), color='#FFDE00')
```

- A) Blue, since the last channel is the largest
- B) Yellow, since red and green are high and blue is zero
- C) Green, since the middle channel is the largest
- D) Red, since only the first channel is on

**944.** Which elements does Assignment 4 require in the re-created Baby Spike chart? Select all that apply.  *(select all that apply)*

- A) An angular axis located at a radius of 11 babies per minute, intersecting the peak
- B) Dashed lines for 6 and 9 babies per minute
- C) A rainbow colour map for the time of day
- D) A separate bar chart of births for each month
- E) Circle tick marks along the axis for each hour

**945.** In the Assignment 4 figure, the 24 hours run clockwise with Midnight at the top and Noon at the bottom. A yellow circle marks the average; teal and blue bands lie inside it through the night hours, and orange and red bands lie outside it during the day, with one tall spike just after 8 AM. Which readings are correct? Select all that apply.  *(select all that apply)*

- A) Fewer babies than average are born during the night hours.
- B) The distance from the centre shows babies born per minute.
- C) The highest number of births per minute occurs just after 8 AM.
- D) Births are spread evenly over the 24 hours of the day.
- E) The angle around the circle shows the month of the year.

**946.** minute counts the minutes since midnight (0 to 1439), and one full turn of the circle is one day. What angle does this line give for 6:00 AM?

```python
theta = 2 * np.pi * minute / 1440
```

- A) π/4, an eighth of a turn
- B) π/2, a quarter of a turn
- C) π, half a turn
- D) 2π, a full turn


## A5 Assignment 5

**947.** Assignment 5 asks for interactive visualizations of diamond weights and baby names. Which of these libraries were you NOT allowed to import for it?

- A) ipywidgets
- B) Plotly Express
- C) Seaborn
- D) pandas

**948.** In Assignment 5 Question 1, a dropdown labelled 'Origin' sits above a heat map of average diamond carat by clarity and colour. Which statements about that dropdown are correct? Select all that apply.  *(select all that apply)*

- A) 'Natural' filters to naturally occurring diamonds only
- B) 'Lab' filters to manufactured diamonds only
- C) 'All' applies no filtering
- D) The dropdown switches the colour map between palettes
- E) The dropdown chooses which variable is averaged in each cell

**949.** In the Assignment 5 heat map with 'Natural' selected, colour runs from D at the top to J at the bottom and clarity from SI2 on the left to IF on the right. The lightest cells of the 'mako' colour map, which mark the highest values, are at the bottom left, and the darkest cells fill the top right. What does this show?

- A) Most of the diamonds sold are colourless and internally flawless
- B) Colour and clarity have no relationship with the carat weight
- C) The most expensive diamonds have the best clarity and colour
- D) The heaviest diamonds on average have the poorest clarity and colour

**950.** df_hm is a DataFrame arranged as a grid of average carat with colour as rows and clarity as columns. Which Seaborn call meets Assignment 5's requirements of the 'mako' colour map and a colour bar running from 0.5 to 1.4?

- A) sns.heatmap(df_hm, cmap='mako', vmin=0.5, vmax=1.4)
- B) sns.heatmap(df_hm, cmap='mako', xlim=0.5, ylim=1.4)
- C) sns.heatmap(df_hm, cmap='mako', center=0.5, robust=1.4)
- D) sns.heatmap(df_hm, palette='mako', range=(0.5, 1.4))

**951.** Assignment 5 Question 1 fixes the heat map's colour bar to a minimum of 0.5 and a maximum of 1.4, whichever origin is selected in the dropdown. What is the benefit of fixing these limits?

- A) It makes the heat map redraw faster after each selection, since the colours are cached
- B) It prevents cells that contain no diamonds from being drawn in the darkest colour
- C) It keeps a given colour meaning the same carat for every selection, so the views are comparable
- D) It forces the clarity and colour grades into ascending order along the two axes

**952.** df has one row per diamond. After this code the clarity columns come out in alphabetical order: IF, SI1, SI2, VS1, VS2, VVS1, VVS2. Assignment 5 wants clarity ordered so that internally flawless (IF) is on the right, as in the reference figure. Which line fixes the column order?

```python
df_hm = (df.groupby(['colour', 'clarity']).carat.mean().reset_index()
           .pivot(index='colour', columns='clarity', values='carat'))
```

- A) df_hm = df_hm.sort_index(axis=1, ascending=False)
- B) df_hm = df_hm.T.sort_index(ascending=True).T
- C) df_hm = df_hm[['SI2', 'SI1', 'VS2', 'VS1', 'VVS2', 'VVS1', 'IF']]
- D) df_hm = df_hm.sort_values(by='IF', ascending=True)

**953.** Which interactive features were required for the 'Top baby names' visualization in Assignment 5 Question 2? Select all that apply.  *(select all that apply)*

- A) Toggle buttons that switch between baby boy names and baby girl names
- B) A text box in which several names can be entered, separated by a space
- C) A slider that restricts the range of years shown
- D) Case-insensitive handling of the names typed into the text box
- E) A hover tooltip that shows the rank of a name in a given year
- F) A limit of six highlighted names at a time

**954.** In the Assignment 5 baby names chart, which names are drawn as faded grey lines in the background?

- A) The top 100 baby names in 2020
- B) The 100 names with the highest total count over 1996 to 2020
- C) Every name that appears anywhere in names.csv
- D) The six names currently typed into the text box

**955.** In Assignment 5 Question 2, what happens when a name that is present in the data is entered in the text box? Select all that apply.  *(select all that apply)*

- A) Its line is drawn in one of the six specified highlight colours
- B) Points are added along its line at each year
- C) The other names' grey lines are removed from the chart
- D) It appears in the legend with a capital first letter and the rest in lowercase
- E) Its line is replaced by a bar chart of the name's yearly counts

**956.** Which stylistic requirements applied to the baby names chart in Assignment 5 Question 2? Select all that apply.  *(select all that apply)*

- A) The y-axis is inverted, so that rank 1 is at the top
- B) Vertical grid lines are drawn at every year
- C) There are no labels on the x or y axes
- D) The x-axis tick marks are every 2 years
- E) All four borders of the plot are kept
- F) Horizontal grid lines are aligned with the y-axis tick marks

**957.** Think of the two controls in Assignment 5 Question 2 in terms of the interactive experiences from the interactivity lecture. The toggle buttons swap the chart between boy names and girl names, and the text box colours the lines of the typed names while the other lines stay faded grey. Which description fits?

- A) The toggle is annotating, and the text box is animating
- B) The toggle is highlighting, and the text box is filtering
- C) The toggle is navigating, and the text box is participating
- D) The toggle is filtering, and the text box is highlighting

**958.** Assignment 5 has three controls: a menu for choosing the diamond origin, a two-way switch between boy names and girl names, and a box for typing names. With ipywidgets imported as widgets, which set of classes matches these three controls, in that order?

- A) widgets.IntSlider, widgets.Play, widgets.IntText
- B) widgets.Dropdown, widgets.ToggleButtons, widgets.Text
- C) widgets.Checkbox, widgets.FloatSlider, widgets.Label
- D) widgets.Text, widgets.Dropdown, widgets.ToggleButtons

**959.** In a solution to Assignment 5 Question 2, text holds the content of the name box. The user types 'Otis MOHAMMAD charlie'. What is names after this line, and which requirements does the line address?

```python
names = text.lower().split()[:6]
```

- A) ['Otis', 'MOHAMMAD', 'charlie']; only the limit of 6 highlighted names is handled here
- B) ['otis', 'mohammad', 'charlie']; case-insensitive input, space-separated names and the limit of 6
- C) 'otis mohammad charlie'; only case-insensitive input, as the string is not split
- D) ['o', 't', 'i', 's', ' ', 'm']; a limit of 6 characters on the names that are typed

**960.** In Assignment 5 Question 2 the text box is case insensitive, and legend entries must start with a capital letter with the rest in lowercase. The user types 'otIS'. Which expression gives the required legend label?

- A) 'otIS'.upper()
- B) 'otIS'.lower()
- C) 'otIS'.strip()
- D) 'otIS'.capitalize()

**961.** The baby names chart in Assignment 5 must have its left, right and top borders removed while the bottom border stays. Given a Matplotlib Axes ax, which line does this?

- A) ax.tick_params(left=False, right=False, top=False)
- B) ax.spines[['left', 'right', 'top']].set_visible(False)
- C) ax.grid(visible=False, which='both', axis='both')
- D) ax.axis('off')

**962.** The baby names chart in Assignment 5 needs y-axis tick marks that range from 1 to 1000 on multiples of 100, matching the reference figure whose ticks read 1, 100, 200, and so on up to 1000. Given a Matplotlib Axes ax, which line produces those ticks?

- A) ax.set_yticks([1] + list(range(100, 1001, 100)))
- B) ax.set_yticks(range(1, 1001, 100))
- C) ax.set_yticks(range(0, 1000, 100))
- D) ax.set_yticks(range(100, 1000, 100))

**963.** df has one row per diamond, with colour, clarity and carat columns. What does df_hm contain after this line?

```python
df_hm = df.pivot_table(index='colour', columns='clarity',
                       values='carat', aggfunc='mean')
```

- A) One row per diamond, sorted first by colour and then by clarity grade
- B) A single row that holds the average carat for each of the clarity grades
- C) A grid with clarity as rows, colour as columns and diamond counts in each cell
- D) A grid with colour as rows, clarity as columns and average carat in each cell

**964.** A solution to Assignment 5 Question 1 uses this code. What does the last line do?

```python
def draw(origin):
    ...  # filter the diamonds by origin and draw the heat map

widgets.interact(draw, origin=widgets.Dropdown(options=['All', 'Natural', 'Lab']))
```

- A) It calls draw once with the list of all three options and then stops
- B) It shows the dropdown and calls draw with the selected option whenever the selection changes
- C) It shows the dropdown, but draw has to be called by hand after each change
- D) It saves the heat map for each of the three options to a separate image file

**965.** The baby names chart in Assignment 5 needs horizontal grid lines aligned with the y-axis tick marks. Given a Matplotlib Axes ax, which call draws them?

- A) ax.grid(axis='y')
- B) ax.grid(axis='x')
- C) ax.axhline(y=0)
- D) ax.set_yticks([])

**966.** The baby names chart in Assignment 5 covers 1996 to 2020 and needs x-axis tick marks every 2 years, including 2020. Given a Matplotlib Axes ax, which line produces them?

- A) ax.set_xticks(range(1996, 2020, 2))
- B) ax.set_xticks(range(1996, 2021))
- C) ax.set_xticks(range(1996, 2021, 2))
- D) ax.set_xticks(range(2, 2021, 1996))

**967.** In the Assignment 5 baby names chart, rank 1 must be at the top of the y-axis. Given a Matplotlib Axes ax on which the ranks have been plotted, which call does this?

- A) ax.invert_yaxis()
- B) ax.set_ylim(1, 1000)
- C) ax.set_yticks([1, 1000])
- D) ax.invert_xaxis()

**968.** Which requirements applied to the heat map in Assignment 5 Question 1? Select all that apply.  *(select all that apply)*

- A) The colour bar has a minimum of 0.5 and a maximum of 1.4
- B) The colour map is 'mako'
- C) Each cell is annotated with the number of diamonds in it
- D) Colourless, internally flawless diamonds are in the top right
- E) The dropdown lists the colour grades from D to J

**969.** A solution to Assignment 5 Question 2 creates its two controls with this code, where widgets is ipywidgets. Which statements are correct? Select all that apply.  *(select all that apply)*

```python
toggle = widgets.ToggleButtons(options=['Baby boy names', 'Baby girl names'])
box = widgets.Text(description='Name:')
```

- A) toggle.value is the label of the option that is currently selected
- B) box.value is the string currently typed into the text box
- C) 'Name:' is shown as the label next to the text box
- D) Both options of toggle can be selected at the same time
- E) box.value is a list of the names, already split at the spaces


## A6 Assignment 6

**970.** In Assignment 6 Question 1, the universities data uses EPSG:4326 (latitude and longitude) and the Canada shapefile uses EPSG:3347 (Lambert conformal conic, units in metres). What goes wrong with this code?

```python
canada = gpd.read_file('canada.shp')            # EPSG:3347
uni = gpd.read_file('universities.geojson')     # EPSG:4326

ax = canada.plot(color='#FFFFE5', edgecolor='gray')
uni.plot(ax=ax, color='#A50F15')
```

- A) The layers use different coordinate systems (degrees versus metres), so the points miss the map
- B) read_file cannot open a GeoJSON file, so the uni table is empty and nothing is drawn
- C) A second plot call always erases whatever was drawn first on the same Axes
- D) The hex colour codes are not accepted by the GeoPandas plot method

**971.** The universities GeoDataFrame uni is in EPSG:4326 and the Canada map is in EPSG:3347. Which line, added before plotting, puts the universities into the map's coordinate reference system, using the method from Lecture 22?

```python
canada = gpd.read_file('canada.shp')
uni = gpd.read_file('universities.geojson')
```

- A) uni = uni.merge(canada, on='geometry')
- B) uni = uni.fillna('EPSG:3347')
- C) uni = uni.to_crs('EPSG:3347')
- D) uni = uni.plot('EPSG:3347')

**972.** Assignment 6 Question 1 shows each university as a point whose size corresponds to its number of students. Why is this kind of map, rather than a choropleth, the natural choice for these data?

- A) Choropleths can only be drawn with Folium, which Question 1 does not use
- B) Choropleths cannot be drawn in the EPSG:3347 coordinate reference system
- C) Universities are point locations with a quantity, not regions that partition the map
- D) Student numbers are categorical, and choropleths need quantitative data

**973.** uni is the universities GeoDataFrame, already in the map's coordinate reference system, with the student numbers in a column named here total_students. Following the proportional symbol example from Lecture 22, which argument makes each point's size reflect its number of students?

```python
ax = canada.plot(color='#FFFFE5', edgecolor='gray')
uni.plot(ax=ax, color='#A50F15', edgecolor='black', ______)
```

- A) cmap=uni['total_students'] / 50
- B) markersize=uni['total_students'] / 50
- C) edgecolor=uni['total_students'] / 50
- D) figsize=uni['total_students'] / 50

**974.** The Question 1 map of Canada includes an inset titled 'Ontario Zoom-In' containing seven universities in Southern Ontario. What is the design reason for the inset?

- A) Southern Ontario lies outside the area covered by the Canada shapefile
- B) The seven universities use a different coordinate reference system
- C) An inset is required whenever a map of a country has a main title
- D) The universities there are so dense that their symbols overlap at national scale

**975.** Select all that apply. Which of these are stated requirements of the Assignment 6 Question 1 map?  *(select all that apply)*

- A) The point size of each university is scaled to its total number of students
- B) The universities are coloured by research funding using a sequential colour map
- C) The borders of each province and territory are highlighted
- D) Titles are included for both the visualization and the Ontario inset
- E) The map is drawn interactively with Folium

**976.** In umbra_lo.shp each row holds the location of the Moon's shadow at intervals of 10 seconds, but the Question 2 figure shows the shadow at 3-minute intervals. Starting from a row at one of the displayed times, which slice keeps one shadow every 3 minutes?

```python
umbra = gpd.read_file('umbra_lo.shp')
```

- A) umbra.iloc[::3]
- B) umbra.iloc[::10]
- C) umbra.iloc[::18]
- D) umbra.iloc[::180]

**977.** In the Assignment 6 eclipse map the shadows of the Moon appear as ellipses rather than perfect circles. What does the assignment say this reflects?

- A) The 10-second sampling of the shadow positions
- B) The partial transparency used to draw the shadows
- C) The curvature of the Earth
- D) The speed of the Moon in its orbit

**978.** Question 2 says to use the coordinate reference system associated with the umbra_lo.shp data set, while the Canada shapefile is in EPSG:3347. Which line follows that instruction before both layers are plotted on one Axes?

```python
canada = gpd.read_file('canada.shp')
umbra = gpd.read_file('umbra_lo.shp')
```

- A) umbra = umbra.to_crs('EPSG:3347')
- B) canada = canada.to_crs('EPSG:3857')
- C) umbra = umbra.fillna(canada.crs)
- D) canada = canada.to_crs(umbra.crs)

**979.** Question 2 asks for the shadows to be a partially transparent black, so that the land (coloured '#9B9E7F') stays visible underneath. Which Matplotlib argument, passed through the GeoPandas plot call, completes the line?

```python
ax = canada.plot(color='#9B9E7F', edgecolor='black')
umbra_3min.plot(ax=ax, color='black', ______)
```

- A) alpha=0.5
- B) zorder=0.5
- C) cmap='gray'
- D) rasterized=True

**980.** Select all that apply. Which of these are stated in Assignment 6 Question 3, the interactive eclipse path?  *(select all that apply)*

- A) It is made with Folium, with a hint to try Folium's GeoJson() function
- B) The tile set is 'ESRI WorldTopoMap' rather than the default OpenStreetMap
- C) The shadows are an opaque black so that the basemap is hidden
- D) The map should be initially centred on the Atlantic Canadian provinces
- E) The shadows are spaced one hour apart

**981.** For Question 3 the map should initially be centred on the Atlantic Canadian provinces. Which pair of arguments, as used in Lecture 22, completes the call so that the starting centre and zoom are set?

```python
fmap = folium.Map(______)
```

- A) center=[47, -62], scale=5
- B) xlim=[47, -62], ylim=5
- C) location=[47, -62], zoom_start=5
- D) key_on=[47, -62], columns=5

**982.** Select all that apply. Assignment 6 draws the eclipse path twice, with GeoPandas and Matplotlib (Question 2) and with Folium (Question 3). Based on Lecture 22, which statements about the two versions are true?  *(select all that apply)*

- A) The Folium map can be panned and zoomed; the GeoPandas plot is a static Matplotlib figure
- B) Both versions are drawn onto a Matplotlib Axes object
- C) The Folium version gets a detailed basemap from a tile set
- D) With GeoPandas the coordinate reference system can be chosen; Folium only uses EPSG:4326
- E) Only the GeoPandas version can show partially transparent shapes

**983.** The assignment provides universities.geojson, canada.shp and umbra_lo.shp 'along with their associated shape files'. Based on Lecture 22, which statement about loading these files is correct?

- A) Each needs a different reader: pd.read_json for GeoJSON and pd.read_csv for .shp
- B) gpd.read_file reads all three, and each .shp relies on companion files such as .shx and .dbf
- C) Only the .shp files can be read; a GeoJSON file must first be converted by Folium
- D) gpd.read_file reads all three, and the .shp files work alone because .dbf and .shx are optional

**984.** Select all that apply. Which statements about the Assignment 6 data sets are correct?  *(select all that apply)*

- A) universities.geojson uses EPSG:4326, which is based on latitude and longitude
- B) The coordinates in canada.shp are in degrees
- C) canada.shp uses EPSG:3347: the North American Datum with a Lambert conformal conic projection
- D) umbra_lo.shp comes from NASA and gives the Moon's shadow in intervals of 10 seconds
- E) universities.geojson contains the boundaries of the provinces

**985.** Select all that apply. Which of these are stated requirements of Assignment 6 Question 2, the GeoPandas eclipse map?  *(select all that apply)*

- A) The shadows are drawn at 3-minute intervals
- B) The map uses the 'ESRI WorldTopoMap' tile set
- C) Each shadow has text giving its timestamp
- D) The land areas are coloured '#9B9E7F'
- E) Everything is reprojected to EPSG:3347


# Answer key


## L1 Introduction

**1.** A. The third learning goal reads 'Build standard visualizations in Python/Jupyter, matching chart type to data type'. The library, screen size and palette are implementation choices; the goal ties the choice of chart to the kind of data being shown.

**2.** B, C, E, F. The slide shows the logos of Python, Jupyter, matplotlib, seaborn, plotly and pandas. Bokeh and d3.js appear later on the Lecture 2 map of plotting libraries, but they are not among the tools the course uses.

**3.** C. Each marker is positioned by one variable only (age), and the lecturer labelled it a '1D scatter plot'. A histogram would bin the ages and draw bars for the counts, and a line plot would join the points; neither is done here.

**4.** B. The handwritten note next to the axis reads CV = STD. DEV / MEAN × 100. (value − mean) / standard deviation is the z-score used in Lecture 3, and inverting the fraction would make the number fall as variability rises.

**5.** D. CV is the standard deviation of the repeated measurements divided by their mean, times 100, so a small CV means the repeat scans gave nearly the same volume. It says nothing by itself about how large the tissue is or how it relates to age; a large CV is what signals poor repeatability.

**6.** B, C, D. The lecturer labelled the figure a '2D scatterplot'; the legend separates M (blue) from F (red), and the y-axis is the CV, i.e. standard deviation relative to the mean in percent. The x-axis is baseline volume in cm³, not time, and no line joins the points.

**7.** B. The lecturer wrote 'CV is higher for IMAT' beside the three adipose-tissue panels. A higher CV means the repeat scans of one person disagreed more; the y-axis range says nothing about which tissue has the largest volume (that is on the x-axis).

**8.** D. The legend calls the line 'Global Regression' and the box gives its equation, so it is a straight-line fit across all points relating slice area to whole-body volume. The short dashed coloured segments, not the grey line, join repeat scans of the same person, and a mean would be a horizontal line.

**9.** B. The lecturer labelled the figure 'line plots'. The timepoints have a meaningful order, so joining each tissue's values shows its trend; a scatter plot is for x-values that need not be ordered, and bars or a heatmap would hide the path each tissue follows.

**10.** A, B, D. Values are percent change from baseline, so every tissue is at 0% at timepoint 1 and a line below zero means the volume fell. Each line has its own coloured label (SAT, Liver, ...). The y-axis is percent change, not cm³, and the timepoints are ordered, so they cannot be shuffled.

**11.** A. The lecturer labelled this panel 'stacked histogram': within each score bin the groups' bars are stacked. A diverging bar plot extends in two directions from a centre line, and a heatmap uses colour rather than bar height for the value.

**12.** C. The annotation reads 'histogram ≡ bar plot': a histogram is drawn with bars whose heights give the count or fraction in each bin. This anticipates Lecture 3's point that many other plots are derived from line, scatter and bar plots.

**13.** A, C, D. The lecturer labelled these panels 'heatmaps'. The colourbar (0 to 1) gives the measure named under each panel, while the printed number is how many images fall in the cell, which is why a column adds up to the group size. All cells are the same size, and blank cells are age and group combinations with no images, not a value of zero.

**14.** B, C, D. The lecturer annotated the axes 'ROIs' (rows) and 'patients' (columns), and the colourbar runs from -5 to 5, the z-score that gives the figure its name. Counts and volumes are not encoded: every cell is the same size and colour carries the z-score.

**15.** A. The lecturer circled r = 0.3005 and wrote 'best correlation': it is the largest correlation coefficient among the panels, so the strongest linear relationship shown. A smaller r means a weaker relationship, and neither the number of points nor the length of the line was the criterion.

**16.** A, B, E. The project slide asks for 'story-driven plots': every plot must serve the narrative and needs a caption or accompanying text. It also requires at least five distinct plot types. Decorative plots that make no point are ruled out, and a single plot type would break the five-types rule.

**17.** B. The slide lists 'improve/worsen?' and 'rate of progress/decline?' under Monitoring. Diagnosis covers which disease or stage, prognosis covers survivability and recovery time, and treatment planning covers choices such as surgery or chemo/radiotherapy.

**18.** D. The slide shows the cover of Andy Kirk's 'Data Visualisation: A Handbook for Data Driven Design' (3rd edition). The other three are well-known visualization books, but they are not the one listed for this course.

**19.** A, D, E, F. The handwritten notes name a 1D scatter plot, a 2D scatterplot, line plots, a histogram and stacked histogram, heatmaps and a correlation plot. Pie charts and treemaps do not appear in the Lecture 1 examples.

**20.** A, B, C. The four panels share one design, but each has its own y-range, so the same height on the page stands for a different percent change in each panel. Within a panel all tissues share one axis and can be compared directly.


## L2 Matplotlib

**21.** D. The notebook says the pyplot submodule 'is almost universally loaded as plt' and that this convention should be adopted. 'import matplotlib as plt' would bind the top-level package rather than pyplot, and matplotlib.plotting does not exist.

**22.** C. The notebook calls the functional API 'the legacy way of plotting' and 'a set of global functions', which many online resources still use. Methods called on Figure and Axes objects describe the object-oriented API instead.

**23.** B. The slide draws a box labelled 'hidden Figure + Axis' under the functional calls: the Figure and Axes exist but are handled behind the scenes. In the object-oriented API you hold them yourself as fig and ax.

**24.** A, B, D. The notebook says the object-oriented interface 'has all the same capability', that the difference is that you explicitly create Figure and Axes objects, and that there is a direct 1-to-1 correspondence between the two. The legacy interface is the functional one, and a Figure can hold several Axes.

**25.** A, C, E. The slide labels the Figure as a 'container' for everything in the plot and each Axes as holding all plot elements, with multiple plots possible in one figure. The nesting never goes the other way, and the functional API also has a Figure and Axes, just hidden ones.

**26.** D. The notebook states that by default Matplotlib uses a width of 6.4 inches and a height of 4.8 inches, a 4:3 ratio. figsize is always given as (width, height), so 4.8 by 6.4 has the two reversed.

**27.** B. figsize is a tuple of (width, height) in inches, so (6, 3) is a wide, short figure. The order is width first, the unit is inches, and a grid of Axes comes from plt.subplots(rows, columns), not from figsize.

**28.** A, B, C. The notebook lists three questions: does the image work better at a particular aspect ratio, what medium are you designing for, and are there surrounding elements such as text to coordinate with. The amount of data and the Python version are not among them.

**29.** B. The notebook says social media may prefer portrait-style (tall) orientations, while embedding in a PowerPoint presentation often works well in widescreen (landscape). The other pairings reverse or invent these examples.

**30.** A, B, C. add_axes() takes [left, bottom, width, height], all as fractions of the figure. ax1 starts at bottom = 0.5 with height 0.5, so it is the top half; ax2 starts at bottom = 0 and is the bottom half. Both have width 1, so they are stacked, not side by side.

**31.** C. The list is [left, bottom, width, height] in fractions of the figure, so [0, 0, 1, 1] starts at the bottom-left corner and spans the full width and height. The numbers are fractions, not inches, and the Axes is created immediately (it is just empty until something is plotted).

**32.** A, D, E, F. xlabel, title and xlim become set_xlabel, set_title and set_xlim on the Axes, and plt.savefig() has the counterpart fig.savefig() on the Figure. legend and plot keep their names (ax.legend(), ax.plot()); there is no set_legend() or set_plot().

**33.** A. On an Axes the label setters are set_xlabel() and set_ylabel(); xlabel() is the name of the global function plt.xlabel(), so ax.xlabel() raises an AttributeError. plot() and legend() keep the same name in both APIs, and set_title() is the correct Axes method.

**34.** D. The notebook rewrites plt.ylabel() and plt.ylim() as ax.set_ylabel() and ax.set_ylim(). The un-prefixed names belong to plt only, set_lim() does not exist, and labels and limits belong to the Axes rather than the Figure.

**35.** A. plt.subplots(2, 1) divides the figure into a grid of 2 rows and 1 column and returns the Figure together with the two Axes, unpacked here as ax1 (top) and ax2 (bottom). A side-by-side layout would be plt.subplots(1, 2).

**36.** C. plt.subplots(2, 1) gives two rows; ax1 is the upper Axes and ax2 the lower one. Each plot() call draws a line (not points) on the Axes it is called on, with the colour and linestyle given.

**37.** A, C, D. The notebook gives two benefits: objects can be built up over multiple cells, and objects can be passed around, for example by functions that return fig and ax. The summary adds that Figure and Axes persist in the notebook's memory. Capability is the same in both APIs, and speed is never claimed.

**38.** C. The notebook's 'Benefit #2' is that you can pass objects around: a function can build a plot and return the Figure and Axes, which makes code more reusable, concise and modular. The caller can keep customising fig and ax afterwards.

**39.** C. The notebook shows that the functional interface 'will not work as you might expect' when code is split over cells: the customisations are lost outside the scope of the cell. With fig and ax stored in variables, the same split works.

**40.** B, D, E. gcf and gca stand for 'get current figure' and 'get current axes': they expose the objects the functional API created under the hood. The notebook notes this only works inside the current cell. The list of lines comes from ax.get_lines(), and Figures and Axes are normally created with plt.subplots().

**41.** B, D, E. tight_layout() readjusts the sizing and positioning of Axes so that all their content is within the frame of the Figure. Axes from subplots() are specially extended so Matplotlib can adjust them, whereas explicitly added Axes keep the position you gave and only trigger a warning. Saving is done by savefig(), and figsize is unchanged.

**42.** C. With the Axes defined from 0 to 100% of the figure, the plotting box takes the whole canvas and the labels fall outside it. Jupyter still displays them, but they are not in the canvas that is saved. The fix is to position the Axes to leave room, or to use subplots() with tight_layout().

**43.** D. Figure objects have a savefig() method, the counterpart of the global plt.savefig(). Saving belongs to the Figure (the whole image), not to an individual Axes, and there is no Figure.save() method.

**44.** C. The notebook says not everything has a dedicated object type: tick marks are stored as lists of tick locations (floats) and tick labels (strings). Line2D is the type used for the plotted lines, not for ticks.

**45.** A. set_xticks() chooses where the ticks go and set_xticklabels() chooses the text shown at each one, replacing the default scientific notation with labels such as '5M'. The data and the axis limits are not changed, and nothing new is drawn inside the plot.

**46.** C. set_yticks() takes the numeric tick locations and set_yticklabels() the strings to display there. set_ylim() and set_ylabel() set the axis range and the axis title, the swapped version gives text where numbers are needed, and the get_ methods only read the current ticks.

**47.** A, B, D, E. The notebook uses color= for the line colour, linewidth= for its thickness, linestyle= for solid, dashed or dotted lines and label= for the legend text. s= sets marker size in scatter() (Lecture 3), not a property of a line.

**48.** B. plot(x, y) takes the x-data first, color= sets the colour, linewidth= takes a number and linestyle= takes a style name such as 'dotted'. The other options swap x and y, swap the two style values, or pass the colour as a legend label.

**49.** C. Each plot() call names its line with label=, and plt.legend() collects those labels; loc='upper left' positions the box. Colours appear as the sample lines in the legend, but they are not its text.

**50.** C. The notebook says that to add a plot of comments against views 'we simply call plt.plot() a second time to draw a second line'. Both lines share the same Axes; nothing is replaced and no new figure is opened.

**51.** B. plt.xlim() and plt.ylim() set the limits of the x- and y-axis as (lower, upper) tuples. They change what part of the data is visible; they do not filter the DataFrame, resize the figure or choose the tick marks.

**52.** B. The notebook ends with 'Pro: Everything can be customized. Con: It can take a lot of manual effort to customize everything.' The slides say the same: every component is customisable, but making 'decent' plots might take a lot of effort.

**53.** A, D, E. The slides circle Matplotlib as the most used library and note that many high-level visualization libraries use it; pandas is annotated 'structured/tabular (e.g. CSVs) data manipulation' and OpenGL 'low-level graphics'. plotly belongs to the JavaScript family, and scikit-plot was annotated 'machine learning'.

**54.** D. The lecturer split the name into 'Mat', pointing to a MATLAB-style API, and 'lib' for library. The same slide quotes Matplotlib as 'a comprehensive library for creating static, animated, and interactive visualizations in Python'.

**55.** A, B, C, D. The slide circles the title, the legend, the x-axis label, the y-axis label, the x-axis ticks and the y-axis ticks. The example has no colourbar and no annotations; those come up in later lectures.

**56.** C. The summary says to create new Figure objects using plt.subplots(): it also creates the Axes, and they are specially extended Axes that Matplotlib can position more easily (for example with tight_layout()). Explicitly added Axes are the ones that caused the saving problem.

**57.** A. The summary says the functional API is sufficient for simple tasks, such as tossing up a plot quickly during initial data exploration. The object-oriented API is preferred for any complex task, because Figure and Axes persist in variables and can be passed around.

**58.** C, D, E. plt.subplots(1, 1) makes one Axes, and both plot() calls draw on it. ax.legend() builds the key from the two label= values and loc= places it; fig.savefig() writes the file. Only set_xlabel() is called, so the y-axis has no label: label='Likes' names the line in the legend, not the axis.

**59.** C, E, F. In the object-oriented API you call methods on the objects you created, such as ax.set_xlabel(), ax.set_xticks() and fig.savefig(). Lines that start with plt. are global functions of the functional API, acting on a hidden Figure and Axes.

**60.** A, C, E. plt.gcf() and plt.gca() return the current Figure and current Axes that the functional API is using, so the object methods then act on the plot just drawn. The notebook warns that this only works within the current cell, and gca() fetches the existing Axes rather than adding one.

**61.** B, C, D. The notebook explains that ticks have no dedicated object: they are lists of tick locations (floats) and tick labels (strings), read with the getters get_xticks() and get_xticklabels(). Getters only read; the matching setters set_xticks() and set_xticklabels() are what change the plot. Line2D objects come from get_lines().


## L3 Line, scatter and bar plots

**62.** C. The notebook says line plots are great for looking at trends between two variables, scatter plots are useful for the relationship between two variables, and bar plots allow comparison between multiple items.

**63.** B. The lecturer wrote that many other plots are derived from these three and that they will do the 'heavy lifting' for most data visualization needs. Matplotlib supports many more plot types, and all of them need labels.

**64.** A, C, D, E. The slide notes that a line plot shows the trend of y with regards to x, that x needs to have a meaningful order, that colours or linestyles distinguish multiple lines, and that curved lines are sometimes used to connect the points. Joining unordered categories would imply a trend that does not exist.

**65.** C, D, E. The slide says a scatter plot shows the x vs y relationship, that x need not be ordered, and that colours or marker styles distinguish different categories or groups. Joining points belongs to line plots and bar length to bar plots.

**66.** A, C, D. The slide's heading is that aspect ratio can greatly influence the line plot visualization: the narrow version makes the slope look steeper and the wide one flatter, although the data are the same. Only the square version was marked with a tick.

**67.** A, B, E. The lecturer noted that Cook visually 'towers' above the rest, matching the title, and that the grey lines are the other, less well-known players. Names sit next to the coloured lines. Dates are ordered, which is what makes a line plot suitable, and a cumulative total can never decrease.

**68.** B, C, D. The lecturer annotated the chart with z = (x − μ) / σ, 'how many σ away from μ', and noted that data from 1991-2020 were used to compute μ and σ. So -6 means six standard deviations below normal, not six percent. The faint lines are the other years (1979-2020).

**69.** C. A z-score subtracts the mean μ from the value and divides by the standard deviation σ, answering 'how many σ away from μ?'. σ / μ × 100 is the coefficient of variation from Lecture 1, a different quantity.

**70.** A. The curve on the slide is marked 68.27% within ±1σ, 95.45% within ±2σ and 99.73% within ±3σ. This is why a value near -6σ, as for 2023 sea ice, is so extreme.

**71.** C. The slide points at .plot() as the Matplotlib method for line plots. subplots(2, 1) gives two rows, ax1 on top and ax2 below, and each plot() call draws a line with the stated colour and linestyle. Markers such as circles or squares would come from scatter().

**72.** B. The slides annotate .plot() for line plots, .scatter() for scatter plots, .bar() for vertical bar plots and .barh() for horizontal bar plots. There are no Axes methods called line(), points(), hbar() or barv().

**73.** A, B, C. Moving up means the y-variable (bottom 90% income) grows while x stays put; moving right means only the top 1% income grows. The chart's own notes say exactly this for the two periods. Year is shown as a label on each point, not as an axis.

**74.** B, C, D. The lecturer noted that each point is a country; colour separates the continents, which is the 'colours to distinguish categories/groups' idea from the scatter-plot slide. The text notes single out particular countries, such as Haiti far below the rest. Nothing is connected, and life expectancy is on the y-axis.

**75.** A, B, E. The lecturer circled the two groups ('shorter span and more frequent' versus 'longer span and less frequent') and noted the dependent variable as y. Every point is one eruption of the same geyser, and a scatter plot does not need ordered x-values.

**76.** D. head(4) keeps the four channel names at the top of the sorted table, and isin() filters df to rows from those channels. A single scatter() call then draws them all in one colour; to tell the channels apart the notebook goes on to use one scatter() call per channel.

**77.** B. Each call to scatter() on the same Axes adds a new group, and Matplotlib gives successive groups different default colours, as in the notebook's plot of four videos. The marker shape stays the default circle unless marker= is given, and earlier groups are not cleared.

**78.** B. The keyword s= sets the size of the points and marker= their shape; 'o' is a circle and 's' is a square. So s=500 with 'o' gives large circles and s=1 with 's' gives tiny squares. s= does not control how many points are drawn.

**79.** A. The notebook says s= changes the size of points: a single number changes all points to that size, and a list of values changes the size on an individual basis. Shape is controlled by marker=.

**80.** D. The notebook says the marker= keyword changes the shape of the points and that they are circles by default, with triangles, squares, stars and others available. s= changes the size, not the shape.

**81.** B. scatter() has no size= keyword; the notebook uses s= for the size of the points. marker='*' is the star marker used in the notebook, plt.subplots() with no arguments returns one Figure and one Axes, and set_xlabel() is the correct Axes method.

**82.** A. Each scatter() call already carries a label=, and ax.legend() is what draws the key from those labels, as in the notebook. A title or axis label does not map markers to channels, and tight_layout() only adjusts spacing.

**83.** A. set_xlim() and set_ylim() set the range of each axis as a (lower, upper) tuple; 1e7 is 10 million. Points outside the range are simply not shown; the DataFrame, figure size and tick positions are not what these calls control.

**84.** C. The notebook says there is sometimes a lot of synergy between scatter plots and line plots: the line plot highlights the trend, and the scatter plot highlights the underlying data. Both layers stay visible on the Axes.

**85.** B. The slide is headed 'combining scatter plot with line plot', and the lecturer labelled the black line 'moving average'. The circles are the underlying yearly values; the smooth line summarises their trend. It is curved, so it is not a straight regression line or a constant mean.

**86.** B. The slide says the height (vertical bars) or length (horizontal bars) represents the value. The other axis is the 'item' or categorical axis, where position only says which item a bar belongs to.

**87.** B. The slide notes 'horizontal is functionally same as vertical': in both, bar length encodes the value and the other axis lists the items. The choice is practical, for example horizontal bars leave room for long labels.

**88.** B. The notebook gives the form .bar(labels, values) for vertical bar plots. barh() would draw the same data as horizontal bars, swapping the arguments would put the counts on the item axis, and plot() would join the values with a line.

**89.** A. The notebook notes the labels are hard to read because they overlap and that one option is to change the orientation with .barh() instead of .bar(). Removing the names loses information, a line would wrongly connect categories, and alphabetical order does not stop the overlap.

**90.** C. The notebook says it is often better to sort bar plots from the largest value to the smallest, 'which we can do by sorting the data itself before plotting', and uses top10_channels.sort_values(by='video_id'). Matplotlib draws bars in the order the data arrive.

**91.** A. barh() draws the first row at the bottom and each later row above it. After an ascending sort the largest value is the last row, so its bar ends up at the top, giving the ranked chart shown in the lecture with the largest channel first.

**92.** D. The lecturer marked the first with a cross and wrote 'does NOT start from 0'. Bar length encodes the value, so cutting the axis at 150 makes a difference of 182 versus 155 look like a several-fold gap. The version starting at zero shows the true proportions.

**93.** D. The alphabetical version is marked with a cross and the quantitative or 'ranked' ordering with a tick. Sorting by value lets the reader see the ranking and compare neighbouring bars at a glance.

**94.** A, B, D. The slides mark a value axis that does not start from 0 and alphabetical ordering as wrong, and the notebook switches to barh() when labels overlap. Joining categories with a line implies in-between values that do not exist, and a truncated axis exaggerates differences.

**95.** A, C, E. The lecturer labelled the chart 'diverging + stacked bar plot' and marked the 'negative' side and 'positive' side of the 0% line. Each country's answer categories are stacked into one bar that adds up to 100%, so length shows shares of respondents, not population, and nothing is binned as in a histogram.

**96.** B. Bar length represents the value, so a bar twice as long as the 1 billion reference stands for about 2 billion people, which is what the lecturer wrote beside it. The lecturer also pointed out that the chart has only one tick mark.

**97.** A, C, D. The notebook stresses that drop_duplicates() removes repeated entries of a video so each is represented once, giving an accurate count per channel. groupby('channel_title').count() then counts videos, reset_index() restores the column, and ascending=False puts the channel with the most videos first. The result has one row per channel.

**98.** D. The notebook uses value_counts() as a simple way to determine how many days a video went trending: it counts how often each video_id occurs, and each occurrence is one trending day. It does not add up views or count per channel.

**99.** B. Months have a meaningful order and the goal is the trend of temperature through the year, which is what line plots are for; colours or linestyles distinguish the three cities. One point or one bar per city would discard the monthly pattern.

**100.** A. Scatter plots show the relationship between two variables, and x need not be ordered, so each student becomes one point. A line through students in arbitrary order would suggest a trend that is not there, and 200 bars compare items rather than show a relationship.

**101.** B, C, E. Each scatter() call adds a group of points to the same Axes, with the shape given by marker= (point, circle, triangle, square) and a name given by label=. ax.legend() then draws the key. scatter() never joins points; that would need plot().

**102.** B, D, E, F. barh(labels, values) draws horizontal bars, so the channel names sit on the y-axis where they do not overlap, and the length of each bar is its video count. Matplotlib keeps the order of the data, which is why the notebook sorts with sort_values() before plotting.

**103.** C, D, E. marker= controls the shape of the points ('^' triangle, 's' square, '*' star) and s= their size, either one number for all points or a list for individual sizes. label= supplies the legend text. The two wrong options swap the roles of s= and marker=.


## L4 Data, tidy data

**104.** D. The slide reads 'data is any sort of recorded information', with examples such as exam scores, census data, medical lab results and images, sales information and anything that is stored. It is not limited to numbers, instruments or summaries.

**105.** B, D, E, F. The slide places data at the centre, linked to four things: the statistical analyses to use, the plot types, the perspective of the story to tell and the stylistic details. Software versions are not part of it.

**106.** B, C, D. The notes under the raw table read: most detailed/granular form, allows for wider exploration, may be expensive to store. Reducing the scope of analysis is a property of summarized data, and the slide's arrows show that raw data cannot be recovered from a summary.

**107.** A, C, E. The notes under the summary table read: provides different data characteristics, may reduce scope of analysis, may provide efficient storage. Granularity belongs to raw data, and individual records cannot be recovered from a summary.

**108.** C. The slide marks the arrow from raw to summarized data with a tick and the reverse arrow with a cross: you can summarise raw data, but you cannot get the individual records back from a summary. Minimum and maximum only bound the ratings, and melting merely rearranges the same summary values.

**109.** B. groupby('Company').count() collapses the movies of each company into one row of counts, the same idea as the 'Movie Count' column of the summarized table on the slide; reset_index() just turns Company back into a column. The individual movies are no longer visible in the result.

**110.** A, B, C, E. The slide shows raw data going through a transform to produce derived data, with the examples range (min-max), distribution (mean/std), percentage, time elapsed and tokens. The raw records are the input to the transform, not its output.

**111.** D. The slide equates continuous with quantitative and an infinite set of values, and categorical with qualitative and a finite set of values. Raw versus summarized is a separate property of data on the same slide.

**112.** C, D. The lecturer circled Original Title and Company as categorical and Rating and Gross Worldwide as continuous. Titles and companies come from a finite set of labels, while ratings and gross are numeric quantities.

**113.** B. The lecturer wrote that in-between values on the y-axis do not make sense: a line implies positions between two movie titles, but nothing exists between categories. Line plots need an axis with a meaningful order; bars suit categorical items.

**114.** A. Movie titles are categorical, so the slide's correct version is a horizontal bar plot with one bar per movie, which is what barh(labels, values) draws. Swapping the axes or changing the linestyle still joins categories with a line, and plotting Rating against itself drops the titles.

**115.** C. The scale runs Textual, Nominal, Ordinal, Interval, Ratio. It adds Textual in front of the NOIR scale of nominal, ordinal, interval and ratio data.

**116.** D. The slide credits Stanley Stevens with originally developing the NOIR scale in 1946. The other names are well known in statistics and visualization but are not the person named on the slide.

**117.** A, B, C, E. The slide defines textual data as human language (unstructured), nominal as categorical without order, ordinal as categorical with order, interval as continuous without a true zero and ratio as continuous with a true zero. The presence of a true zero is what separates ratio from interval.

**118.** A, D. The slides tag nominal and ordinal data as qualitative and interval and ratio data as quantitative. Textual data is unstructured human language that first has to be transformed.

**119.** B. The slide shows unstructured text being transformed into key properties (e.g. keyword frequency) or relational characteristics (e.g. LLM tokenization and embeddings). Only after such a transform is there something structured to analyse or plot.

**120.** A, B, D, F. The nominal slide shows gender of a survey participant, meals on a restaurant menu, sport events in the Olympics and T-shirt colours: categories with no order. Medal types and star ratings have an order, so the lecture used them as ordinal examples.

**121.** B. The lecturer used exactly this example: nominal data may use numeric labels, but there is no order to those labels. Treating the codes as ordered or measuring distances between them would invent structure that the categories do not have.

**122.** A. Sizes are categories that are ordered from smallest to largest, which the lecture summarised as ordinal data = nominal data + a notion of order. They are not interval or ratio because the gaps between sizes are not equal measured amounts.

**123.** A. The lecture's interval example is temperature in °C: consecutive values are separated by equal and consistent amounts, values can be negative, and zero is not a true zero. For that reason ratios are not meaningful: 20°C is not twice as hot as 10°C.

**124.** A, B, C. The interval slide notes: can have negative values, not a true zero, and consecutive values separated by equal and consistent amounts. Ratios are not meaningful for interval data, and the slide tags it as quantitative.

**125.** A, B, D, F. The ratio slide shows age in years, forecast rainfall in mm, number of book sales and long-jump distance: each has a true zero meaning 'no amount', so ratios such as 'twice as much' are meaningful. Latitude and longitude were interval examples, and star ratings were ordinal.

**126.** A, C, E. The notebook and slides define tidy data by three rules: every column is a variable, every row is an observation and every cell is a single value. Tidy data can contain text columns and can be in any row order.

**127.** D. Rating is one variable, but here it is spread over 'Marvel Rating' and 'DC Rating' (and likewise for gross), with the company hidden in the column names. The tidy version has a single Rating column plus a Company column.

**128.** D. The value column mixes two different variables, ratings and gross figures, so a column is no longer a single variable. This is the layout that melt() produces; each cell still holds one value and the title still identifies the movie.

**129.** D. One movie is one observation and should occupy one row. Here each observation is spread over two rows, breaking the rule that every row is an observation. The columns themselves are still one variable each.

**130.** C. Each cell holds two values, a rating and a gross figure, so the rule that every cell is a single value is broken. Each row is still one movie; the fix is to split the column into Rating and Gross Worldwide.

**131.** A. The final slide notes that tidy data was originally popularized by the R programming language, and then shows the pandas functions melt and pivot that reshape data in Python.

**132.** A. The notebook describes melt() as a way to convert column data into key-value pairs, and the pandas documentation on the slide says it unpivots a DataFrame from wide to long format. Spreading keys back into columns is what pivot() does, and neither function aggregates.

**133.** B. The notebook says melt() takes a list of columns that act as the identifier variables and a list of columns that are converted into key-value pairs. Both arguments name columns, not rows, and nothing is renamed apart from the new 'variable' and 'value' columns.

**134.** A, D, E. The three value_vars are replaced by a 'variable' (key) column and a 'value' column, so each of the 14 movies gets three rows: 42 in total. The notebook stresses that all of the same data is present, just arranged differently; melt() does not aggregate anything.

**135.** D. Both id_vars are kept as columns, and the two value_vars become a 'variable' column and a 'value' column, giving two rows per movie: 28 rows. This is the 'multiple variables in a single column' table that the slides marked as not tidy.

**136.** C. id_vars names the identifier column, here Gross Worldwide, which stays as it is. The columns in value_vars are converted into key-value pairs held in two new columns that pandas calls 'variable' and 'value'.

**137.** C. melt() stacks the melted columns one after another, so a movie's Company, Rating and Gross Worldwide rows are far apart. Sorting by Original Title places them next to each other; it does not remove rows, change the index or sort the values.

**138.** C. The boolean filter keeps only the rows whose key in the 'variable' column is 'Gross Worldwide', and .value then selects their values: one gross figure per movie. Titles are in the Original Title column, and nothing is averaged.

**139.** A. In the melted table each movie has one row per melted column, so filtering on the title returns three rows, each holding a key in 'variable' and its value in 'value'. One row with three columns is the tidy layout that pivot() would give back.

**140.** A. After the melt, ratings and gross figures both live in the single 'value' column, so df2['Rating'] does not exist. The notebook makes this point: the data are hard to plot in this form, while the original tidy DataFrame works because the x and y data are in separate columns.

**141.** A. With tidy data every row is one movie and every variable has its own column, so the x and y data can be passed straight to scatter(). The notebook contrasts this with the melted table, where both variables share one column. scatter() neither groups nor connects points.

**142.** A. pivot() takes the identifier variable(s) as index, the column that contains the key names as columns, and the column that contains the values as values. Melting again only makes the table longer, and the other argument orders put keys and values in the wrong roles.

**143.** B. pivot() makes one column for each distinct key in the 'variable' column and fills it from 'value', so the melted table is un-melted. reset_index() then turns the identifier, Original Title, back into a regular column.

**144.** B. The notebook notes that pivot() will set the index of the resulting DataFrame to the identifier variables and that, just as with groupby(), applying reset_index() changes those back to regular columns.

**145.** B. Because the title uniquely identifies each movie, the melt loses nothing and pivot() can un-melt it: each key in 'variable' becomes a column again and each movie is back on one row. pivot() does not aggregate; the pandas documentation on the slide says so explicitly.

**146.** B, C, E. The notebook explains that melting with a non-unique identifier loses information: there is a rating of 8.7, but which movie is it? All values are still there, yet we no longer know how to associate them, so pivot() cannot un-melt the data. The melt itself runs without complaint.

**147.** A. pivot() needs the index to identify each observation. Two company names cannot distinguish 14 movies, so the link between a title, its rating and its gross is gone. The notebook concludes that we cannot use pivot() to un-melt this data.

**148.** A, C, E. The notebook summary says melt() and pivot() are useful for managing the shape of your data, for making untidy data tidy, and for matching the API of another library. The pandas text on the slide states that pivot() does not support data aggregation, and melt() rearranges columns rather than deleting them.

**149.** B, C, E. The notebook says pivot() requires three arguments: the identifier variables, the column that contains the key names and the column that contains the values. pivot() does not remove columns and, as the slide notes, does not support data aggregation.

**150.** B, C, E. After the melt each movie has one row per melted column, so keeping the rows whose key is 'Rating' leaves 14 rows. The key sits in 'variable' and the rating in 'value'; there is no Rating column any more, and nothing is aggregated.

**151.** B, C, D. The ordinal slide shows T-shirt sizes, Olympic medals and a 1-to-5-star satisfaction rating: categories with a notion of order. T-shirt colours have no order (nominal), latitude and longitude were interval examples, and age in years is ratio data.

**152.** A, B, C. Age and rainfall are ratio data: zero is a true zero meaning 'no amount', so ratios such as 'twice as old' are meaningful. Temperature in °C is interval data: equal steps are meaningful, but zero is not a true zero, so the lecture stresses that 20°C is not twice as hot as 10°C.


## L5 Matplotlib customizations

**153.** A, B, E. The slide lists complete control, all elements modifiable and really creative designs, with the caveats that customization is MANUAL and creative designs require TRIAL AND ERROR. Automatic statistics are a Seaborn advantage from the next lecture, and figure-level elements such as the figure background can be changed too.

**154.** B. The slide equates a Marimekko or mosaic chart with a variable-width stacked bar plot: each bar's width carries information (here the span of an age bracket) as well as its stacked heights. Histograms, violin-style densities and area plots are different chart types.

**155.** B, D, E. The notebook computes x_pos as (Max age + Min age) / 2 and x_width as Max age - Min age, then draws a solid bar from 0 to the lower recommendation and a hatched bar from the lower to the upper recommendation. Heights are hours of sleep, not head counts, and the widths genuinely differ between bars.

**156.** B. x_pos is the midpoint, (12 + 6) / 2 = 9, and x_width is the span, 12 - 6 = 6. A bar centred at 9 with width 6 covers ages 6 to 12 exactly, which is why the midpoint and not the left edge is stored.

**157.** D. bottom= sets where the bar starts and height= is how far it extends from there, so the bar runs from lower to lower + (upper - lower) = upper. It does not start at 0 because bottom= is given, and height is an extent, not an end coordinate.

**158.** A, B, E. The notebook points out hatch= for the top bar, edgecolor= for the line separating the bottom bars and width= for each bar's own width. height= is the extent measured from bottom=, not the top coordinate, and bottom= is a y start position, not a colour.

**159.** D. The notebook says the colours can be grabbed from the original image using most standard image editors and then lists them as hex codes such as #051b2c. They are not stored in the data file and no palette or colormap is involved.

**160.** C, D. The notebook comments fig.patch.set_facecolor as setting the background colour outside the axis and ax.set_facecolor as setting it inside the axis, so the two regions get different colours. Neither call changes the colour of bars or other plotted elements.

**161.** B. length=0 shrinks the tick marks to nothing while labelcolor= only changes the colour of the labels, so the numbers remain without the little marks. The notebook describes this as wanting labels at these locations but not the tick marks themselves.

**162.** D. set_yticks(range(0, 25)) places 25 ticks, one per hour, and set_yticklabels supplies one label per tick, where an empty string leaves that tick unlabelled. The result is minor-looking marks every hour with numbers only at 0, 6, 8, 10, 12, 18 and 24.

**163.** C, D, E. The notebook explains that tick labels are centred by default, which suits 1, 6, 12 and 18 but not the '65 and older' label, so that label is left blank and added with ax.text at the right spot. The tick position itself still exists, and ax.text happily draws at a negative y value below the axis.

**164.** A. rotation='horizontal' turns the label so it reads left to right, the \n splits it over two lines, and set_label_coords repositions it so it is not perfectly centred along the y-axis. The notebook lists this as the third tweak of Step 2; the label stays outside the plotting area.

**165.** A, C, D. The notebook says the y tick marks are offset from the frame by repositioning the left spine outward slightly; the spine line is then hidden with set_visible(False) while its ticks and labels remain. Neither line touches the tick labels or the axis limits.

**166.** C. The first list holds the x values and the second the y values, so the two points are (18, 0) and (18, 24): a vertical line at age 18. linestyle='--' makes it dashed; no markers are requested.

**167.** B. ax.text uses data coordinates, so y = -1.6 lies below y = 0, and the notebook uses exactly this to write 'year old' under the tick labels. Text is not clipped to the frame and it does not change the limits, unlike line plots, which the notebook notes are not drawn outside the frame.

**168.** A. The notebook draws a circle with scatter as a base and then an overlapping, offset circle in the same colour as the background, which leaves a crescent visible. No special marker, wedge or font glyph is used; the point is that simple elements can be combined creatively.

**169.** A. Each pass computes two points at the same angle, one at radius r1 and one at radius r2, and joins them with ax.plot, giving a short radial line. Repeating for 24 angles makes the rays; the notebook describes the sun as a circle with lines around it (it uses Python's math module for the cosine and sine, which behaves the same as NumPy here).

**170.** B. The notebook explains that the area below the x-axis is outside the frame, where line plots are not drawn, so it circumvents the problem by making a new axes in that part of the figure and drawing the lines there. The other reasons are not restrictions of Matplotlib.

**171.** C, D, E, F. fig.add_axes creates an extra axes whose tuple is left, bottom, width and height as fractions of the figure, not data limits. Hiding the spines, emptying the ticks and matching the facecolor make it invisible, so only what is later drawn on it shows. The main axes is untouched.

**172.** C. marker='<' is a left-pointing triangle, so a single scatter point at the end of the line serves as the arrowhead; the right arrow uses marker='>'. The lecture builds arrows from a line plot plus a scatter marker instead of a dedicated arrow function.

**173.** A, D, E. The notebook makes the sun from line plots around a single scatter point and writes every label with its own ax.text call at hand-picked coordinates. The hatched band is a second ax.bar per age bracket with hatch=, and no histogram or area fill is used.

**174.** A, D, E. The summary says most code is text(), plot() and scatter() calls plus changes to existing elements such as spines and facecolors, that issues were solvable with simple Matplotlib used creatively, and that the final look is what matters. It also admits some minor differences from the original remain, and no extra library was used.

**175.** C. The summary states that what matters is the final visual look, not how clean the implementation is, because most visualizations are unique (rarely repeatable). The other options are not claims made in the course and are not true of the libraries.


## L6 Seaborn

**176.** C. The slide describes Seaborn as a high-level interface for statistical plots built on top of Matplotlib, the core plotting library. pandas supplies the data but is not the plotting layer underneath Seaborn.

**177.** C. The slide notes Matplotlib offers fine-grain control but needs manual effort to make "decent" visualizations, and that Seaborn aims to retain fine-grain control without all the manual effort. Seaborn still uses Axes objects and works closely with pandas.

**178.** B, C, E, F. The slide lists six advantages: pandas integration, opinionated defaults, automatic statistical transformations, easy colour palettes, a high-level interface for aesthetics, and being built on Matplotlib. Seaborn output is static Matplotlib objects, so it is neither interactive by default nor independent of Matplotlib.

**179.** B. The handwritten note beside "opinionated" reads that recommended values based on the data are chosen by default. The defaults can still be overridden, and the point is that you do not have to specify everything yourself.

**180.** A, B, C. The notes read: can directly pass column names; computes mean, error bars etc.; creates modifiable Matplotlib objects. For palettes the note says sensible colour palettes are chosen by default, and for aesthetic elements it says themes, so the last two pairings are wrong.

**181.** A. The notebook explains it began as an inside joke during early development, referring to Samuel Norman Seaborn from The West Wing. The lesson it draws is to choose names carefully because they are hard to change once established.

**182.** C. The notebook loads the file with parse_dates=['trending_date', 'publish_time'] and notes that the month is extracted from the date information parsed as datetime at load time. The .dt accessor works on datetime columns, not on plain strings.

**183.** A. Grouping by channel_title and calling nunique() counts distinct video_id values per channel; sorting that count in descending order and taking head(4) keeps the four largest, and .channel_title returns their names. Views are never used in this chain.

**184.** D. The notebook notes that 'per month' and 'per channel' tell us which columns to group by, here channel_title and trending_month. The column being averaged is views, the quantity the question asks about.

**185.** D. A Matplotlib legend lists artists that were given a label, and the lecture's version passes label=channel in ax.plot before calling ax.legend(). Calling legend earlier would not help, and hue= is a Seaborn argument, not a Matplotlib plot argument.

**186.** C. lineplot with month on x, views on y and hue set to the channel averages the views for each month and draws one coloured line per channel. Swapping x and hue changes what the lines mean, scatterplot draws every video as a point, and omitting hue pools all channels into a single line.

**187.** A. The notebook says Seaborn calculated the averages itself and added shading that represents the 95% confidence interval for the average. No groupby is needed beforehand, and it is the mean, not the sum or the raw rows, that forms the line.

**188.** A, B, C. The notebook stresses that the Seaborn plot needed one line, that no groupby was required because Seaborn computed the averages, and that the confidence-interval shading came for free. It plots the average, and the raw DataFrame is passed in directly.

**189.** A, C, E. The notebook lists x= and y= as a DataFrame column or an array of data, data= as a pandas DataFrame that other arguments can reference, and hue= as the grouping variable for differently coloured lines. A DataFrame is passed directly, and hue is a variable, not a fixed colour.

**190.** C, D. The notebook's two highlighted points are that Seaborn functions return a Matplotlib Axes, so all regular Matplotlib functionality can be used with it, and that Seaborn can draw onto existing Axes via ax=. The other two statements contradict this integration.

**191.** B, C, E. hue='channel_title' gives one coloured line per channel and legend=False suppresses the legend. Because sns.lineplot returns a Matplotlib Axes, the ordinary Axes methods set_title and set_yscale('log') work on it; they are Matplotlib methods, not Seaborn ones.

**192.** A. Seaborn draws onto an existing Axes when that Axes is passed with the ax= parameter, so ax=ax2 targets the right-hand panel. data= is for the DataFrame, and the lecture's functions take an Axes, not a figure or subplot number.

**193.** A, B, C. The notebook shows this exact pattern with the comment 'mix of arrays and data keys': df.trending_month and df.channel_title are Series passed directly, while 'views' is looked up in data=. The plot is the same as when all three are column names.

**194.** A. With tidy data each variable is its own column, so x, y and hue can each be mapped to one column name. In the wide layouts the channel or the month is spread across column headers, so there is no single column to hand to hue= or x=.

**195.** A, C, D. hue= maps the channel to colour, and the notebook adds marker styles based on channel title using the style= parameter, so colour and shape both identify the channel; ax=ax draws onto the existing Axes. Nothing in the call controls marker size or creates extra panels.

**196.** D. Because Seaborn draws on a Matplotlib Axes, the notebook simply calls the Axes methods set_xscale('log') and set_yscale('log') after plotting. Palettes and style= control colours and markers, not axis scaling, and averaging would throw away the individual videos.

**197.** A, C, D. The summary says Seaborn is a high-level interface to Matplotlib that still permits all the fine-grain tuning, lets you skip tedious tasks, gives a nice aesthetic and performs many transformations. It works with pandas rather than replacing it, and the notebook repeatedly customizes the returned Axes.


## L7 Histograms, box and violin plots

**198.** A. i = 0.25 x 7 + 1 = 2.75, so the value lies 0.75 of the way from the 2nd value (15) to the 3rd value (18): 15 + 0.75 x 3 = 17.25. 16.5 is the plain midpoint, and 15 or 18 would only be right if i were an integer.

**199.** C. When i is not an integer it is split into an integer part k = 6 and a decimal part d = 0.25, and the value is x_k + d (x_(k+1) - x_k). On the slide this gives the third quartile 30 + 0.25 (34 - 30) = 31. Averaging or rounding is not the lecture's rule.

**200.** C. The slide gives the standard deviation as the square root of (1/(n-1)) times the sum of (x_i - mean) squared; for the example data it is the square root of 656/7, about 9.68. The mean divides by n and describes the centre, not the spread.

**201.** B, C, D. The slide labels the mean as the average price, brackets the 25% to 75% rows as the typical price range, and then asks what about the shape of the data, which motivates histograms. The 50% row is the median, and the number of cars is the count row.

**202.** A. The slide notes that histograms are similar to bar plots but the x-axis is also quantitative, divided into discrete quantitative bins. A histogram uses one quantitative variable and counts how many values fall in each bin.

**203.** C, D, E. The slide marks the coarse bin size (20 bins) as not enough detail, the fine one (1000 bins) as too much detail, i.e. noisy, and the middle one (100 bins) as the appropriate choice that exposes two peaks. Bin size clearly changes the shape the reader sees.

**204.** A. Each bar of a cumulative histogram counts all cars up to that price, so a plateau means the running total has stopped growing. The lecture's note reads that almost all cars are below about $38K. A flat cumulative curve means few new cars, not many.

**205.** B. The annotations read "most variety" under the US panel, "focus on darker shades" under Nigeria and "mainly have lighter shades" under Japan and India. The position of the bars along the lightness axis, not their total height, carries that message.

**206.** A. The slide lists density=True as normalizing the area to 1; the shape is unchanged and only the y-axis values differ. A running total is what cumulative=True gives, and a smoothed mirrored shape describes a violin plot.

**207.** B, D, E. The slide says bins can be the number of bins n or a list of bin edges for variable widths, and that other arguments can normalize the area (density=True) or plot the cumulative distribution (cumulative=True). hue= is listed on the Seaborn side of the slide, for sns.histplot.

**208.** A, B, C, E. The slide lists binwidth, hue, multiple, element, stat and cumulative as useful histplot options. density_norm and inner belong to sns.violinplot in the notebook, where they control violin width scaling and the interior drawing.

**209.** A, C, D, E. The slide labels the box edges as Q1 and Q3, the interior line as the median, the whiskers as 1.5 x IQR with IQR = Q3 - Q1, and the circles beyond them as outliers. The mean is not drawn, and the box thickness carries no data.

**210.** B. IQR = Q3 - Q1 = 10,000, so the upper limit is Q3 + 1.5 x 10,000 = 35,000. 30,000 uses 1 x IQR, 25,000 adds 1.5 x IQR to Q1 instead of Q3, and 15,000 is 1.5 x IQR on its own without adding it to Q3.

**211.** B. The lecture states that box plots are excellent for comparing distributions of multiple categorical items, while histograms show one distribution at a time. Pooling brands or showing shares of a total discards the per-brand distributions.

**212.** B, C, E. The key marks the 10th percentile, 25th percentile, median, 75th percentile and 90th percentile, and the lecture annotates the rows as running from top earners to bottom earners. Unlike the standard box plot, the whiskers stop at fixed percentiles and no outliers are drawn.

**213.** A, D, E. The slide puts the two side by side: Matplotlib takes a list of distributions, while Seaborn takes column names for x= and y= from data= and uses hue= for nested grouping. hue= is a Seaborn argument, and Seaborn does the splitting by category itself.

**214.** A. The quantitative column is on x and the categorical column on y, so the boxes are horizontal with one row per brand; hue= adds nested grouping, splitting each brand into a Manual and an Automatic box. This is the example on the lecture slide.

**215.** A, B, C. The slides sketch histogram bars under a violin and label it a smoothed, mirrored version of a histogram, and state that like box plots violins are excellent for comparing multiple categories. They show the shape, unlike box plots, and they are not cumulative.

**216.** D, E. The 100-bin histogram and the Hyundai violin both show two peaks; the lecture notes that violins show the shape, unlike box plots, and sums up a violin as a box plot plus a histogram. A box plot reduces the data to quartiles, a coarse histogram merges the peaks, and a mean is a single number.

**217.** A. The "Migration Waves" graphic is shown under the heading of non-mirrored violin plots: smoothed shapes like violins, but the two sides are not copies of each other. Variable-width stacked bars are the Marimekko chart from a different lecture.

**218.** A. The slide annotation says to swap x= and y= to get horizontal or vertical orientation. split=True merges two hue levels into halves of one violin, multiple= is a histplot option, and moving the category to hue changes the grouping, not the orientation.

**219.** C. The summary slide notes that in Seaborn a box plot is sometimes plotted inside a violin plot, and the notebook says the interior of the violin has a miniature box plot overlaid on it. It can be changed with the inner= parameter.

**220.** C. The notebook states that the height of each bar is the average number of views for that month and that, as with lineplot, the error bars reflect the 95% confidence interval for the average. Seaborn does the aggregation that Matplotlib would need a groupby for.

**221.** A. The notebook validates the bar plot by grouping on trending_month and taking the mean of views, because barplot shows the average per category. count() would give what countplot shows, and grouping by views or sorting does not aggregate per month.

**222.** A. countplot calculates the number of items in each category for you, here the months. barplot shows the mean of views per month, boxplot shows the distribution of views per month, and the histogram bins views rather than counting videos per month.

**223.** A, C, D. The notebook says both plots show exactly the same information, but the line plot is clearer and its shaded error bands are more intuitive, while the bar plot has a lot of visual complexity and may be best for comparing channels for only one month.

**224.** A, C, E. The notebook lists count (the default), frequency (observations divided by the bin width), probability or proportion (heights sum to 1), percent (heights sum to 100) and density (area equals 1). A running total is the cumulative option, not a stat value.

**225.** B. The notebook notes that visually the shape of the distribution is the same and it is the scale on the y-axis that changes, from counts to percentages that sum to 100. The number of bins and the orientation are unaffected, and the bars are not cumulative.

**226.** A. The notebook says multiple= accepts layer (the default), stack, dodge or fill. 'stack' piles the bars of the hue groups on top of each other; side by side is 'dodge', filling each bin to 1 is 'fill', and no separate subplots are made.

**227.** D. The notebook explains that bins= offers built-in ways to create the bins automatically, or takes the number of bins, or a list of bin edges. Here bins=60 asks for 60 bins. Categories are handled by hue= and colours by palette=.

**228.** A. The notebook links March and December back to the countplot, where those months had the fewest trending videos; with so few values the distribution looks very narrow. Box plots have no bins, and Seaborn does not remove outliers.

**229.** A, C, E. The notebook describes density_norm as area (same area), count (width scaled by observations) or width (same width), inner='quartiles' as lines at the quartile positions, and split=True as two halves of one violin. hue= is used with violinplot to add nested grouping.

**230.** B. With hue= alone the two channels' violins are drawn side by side in each quarter; split=True instead draws them as two halves of a single violin. No subplots are created and nothing is cut at the median.

**231.** A, B, D. The notebook obtains the current palette with sns.color_palette(), sets one with sns.set_palette(), and says palette= accepts a name, a palette object or a list of colours given by name or RGB value. It also states that all of the plots in the notebook accept palette=.

**232.** D. The notebook explains that a future Seaborn version will require hue= to be specified when palette= is used, and shows the advised workaround: assign the x variable to hue and switch the legend off, since it would only repeat the axis labels.

**233.** C. The summary states that most functions use the same syntax with x=, y=, data=, hue= and palette=. bins, stat and multiple are specific to histplot, and the other sets belong to pie or waffle charts and to Matplotlib's bar.

**234.** B, C, E. hue= plots one distribution per channel, bins=40 sets the number of bins, and the notebook notes that by default the histograms are layered on top of each other (multiple='layer'). Stacking needs multiple='stack', and the default stat is count, not percent.

**235.** C. The slide pairs Matplotlib's .hist(x, bins=n) with sns.histplot(), whose bins argument works similarly. countplot counts items per category rather than binning a quantitative variable, barplot shows an average, and boxplot summarises the distribution with quartiles instead of bins.

**236.** B, C, E. The notebook adds nested grouping with hue=, so each month shows one box per channel, and box plots show the median, the inter-quartile range and outliers. The box top is the 75th percentile, not the mean, and Seaborn works directly from the unaggregated rows.

**237.** D. With density_norm='count' the width of the violins is scaled by the number of observations. 'width' forces every violin to the same width, inner='quartiles' only changes what is drawn inside the violin, and split=True is for showing two hue groups as halves of one violin.


## L8 Hierarchical plots

**238.** A, B, C, F. The overview slide shows a pie chart, donut chart, sunburst chart, Venn diagram, tree map, waffle chart and dendrogram. Violin plots belong to the lecture on distributions and the Marimekko chart to the Matplotlib customization lecture.

**239.** A, D, E. The slide notes it is visually easier to compare ONE OR MORE vs ALL than ONE vs ONE, and the notebook says pie charts are for part-to-whole comparisons and are not as good as bar plots for direct comparison between items. Many categories are better shown as bars, and spread is shown by distribution plots.

**240.** C. The slide states the parts of a pie must sum to 100%, otherwise we have a corrupted plot. Here the percentages overlap and total 155%, so they are not parts of a single whole. Slice count and ordering are not the problem, and a donut has the same requirement.

**241.** C. The whole is 211 + 150 + 130 + 103 + 100 = 694, and 211 / 694 is about 30.4%, the figure written on the slide. 21.1% treats the count as tenths of a percent, 25% assumes a quarter, and 42.2% would need a whole of only 500.

**242.** A, B, D. The slides ask whether angle A is greater than angle B to show that angles are harder to gauge than lengths, note the pie is harder to interpret with so many parts, and conclude that bar charts may be better for comparing many items. The 20 slices still sum to the whole, and the sorted bars make the ranking obvious.

**243.** B. The lecture labels the 93% slice the dominant species: a single large part against the whole is exactly what a pie shows well. Comparing the two small slices with each other, trends over time or variation between places are not what this pie encodes.

**244.** A, C, D. The slide calls donut charts hollowed-out pie charts, notes you interpret arc lengths instead of angles but that functionally there is no difference, and says the centre frees up real estate for a title, legend and so on. Adding levels of hierarchy is what a sunburst chart does.

**245.** B. The slide annotates sunburst charts as donut charts extended for hierarchical data: the root sits in the centre, tier 1 is the inner ring and tier 2 the outer ring. Pulling slices apart is the explode option of a pie.

**246.** A, B, C. The slide writes A + B + C = 100% and (A1 + A2) + (B1 + B2) + (C1 + C2) = 100%, with the lower-numbered tier as parent and the higher tier as children nested within their parent. So each child sits directly outside its parent and the outer ring is the same whole, not double.

**247.** B, C, D. The slide says to use overlapping circles or any shape to show relationships between multiple items, that Venn diagrams are particularly useful for showing intersections, and that the size of the contained area is usually not important. The lecture also warns they are hard to interpret beyond two or three sets.

**248.** C. For n sets a Venn diagram has 2^n - 1 regions, so 2^5 - 1 = 31; the lecture's examples are 15 regions for 4 sets and 127 for 7 sets. 32 forgets to subtract the empty combination, 25 is 5 squared and 10 is the number of pairs.

**249.** B. The lecture contrasts a Venn diagram, which shows ALL intersections (2^n - 1 regions), with an Euler diagram, which does NOT show all intersections. With four sets a Venn diagram would need 15 regions, including ones where D meets B and C.

**250.** A. The lecture shows a 7-set Venn diagram with 2^7 - 1 = 127 regions and notes that Venn diagrams are hard to interpret beyond 2 or 3 sets. Region areas usually do not matter in a Venn diagram, and there is no odd-number restriction.

**251.** B, D, E, F. The slides state that the area of the rectangle is proportional to the value, that rectangles MUST be scaled consistently, that the tiling algorithm means less freedom to arrange items, and that there is no meaningful sort order of values within each tier. Tree maps are also shown with two tiers.

**252.** D. The lecture shows this faulty tree map next to a corrected one under the note "fix scaling": rectangles must be scaled consistently, because area is what encodes the value. Sort order within a tier is explicitly not meaningful in a tree map.

**253.** A. The annotation on the Finviz tree map reads that tree maps are better than sunburst charts for showing many parts to the whole; sectors are tier 1 and industries tier 2. Tree maps use rectangle areas, not angles, and they do not show intersections.

**254.** D. The slide's note says to use colour to highlight particular tiles. Area still encodes the value, the grey tile is part of the whole, and the example does not assign one colour per tier.

**255.** B, C, E. The slide circles a single square as representing a unit and writes A + B + C = 100%; the Bloomberg example then reads shares by counting, e.g. 237 of 300 squares = 79%. Area proportional to value describes a tree map and intersections a Venn diagram; waffle squares are all the same size and each has one colour.

**256.** D. 56 of 300 squares is 56 / 300, about 18.7%, as worked out on the slide (alongside 237 / 300 = 79% and 7 / 300 = 2.3%). 23.6% wrongly divides by the 237 squares of another group, and 56% treats the count as a percentage.

**257.** B. The notebook says waffle maps are similar to tree maps, but show the percentages on how an item is broken down into constituent categories, using countable squares. Intersections are the job of Venn diagrams and distributions of histograms, box and violin plots.

**258.** B, C, E. The slide marks the root node, intermediate nodes, branches (the connecting lines) and leaves or leaf nodes at the ends. Tiers is the term used for the levels of sunburst charts and tree maps, and leaves by definition have no children.

**259.** B. The example is shown under dendrograms and the bars at the leaves are annotated as a bar plot: the tree gives the hierarchy and the bars add a quantitative value per leaf. There are no area-scaled tiles, rings or set overlaps.

**260.** C. The lecture shows the Flare visualization library's class hierarchy as a (radial) dendrogram, a tree diagram of root, intermediate nodes and leaves. Waffle and pie charts need parts of a quantitative whole, and a Venn diagram shows set intersections rather than nesting.

**261.** A, B, C, F. The notebook introduces matplotlib_venn for Venn diagrams, squarify for tree maps and PyWaffle for waffle maps, and notes that Matplotlib can intrinsically make pie charts using plt.pie() or ax.pie(). Seaborn is only used there to supply colours.

**262.** B. The two conditions are combined with &, so a row must satisfy both: Year equal to 2016 and Medal not missing. notna() is True where a medal value exists; | would be needed for an either-or filter.

**263.** D. The notebook says it drops duplicates to count each athlete only once: after selecting NOC and ID, repeated (country, athlete) rows collapse to one, and count() then gives athletes per country. Countries are made unique by the groupby, not by drop_duplicates.

**264.** B, D, E. head(8) keeps rows 0 to 7, and the new row with index 8 gets the label "Other" and the sum of counts['ID'] from position 8 onward, i.e. every remaining country. The pie is thereby limited to nine parts while the parts still add up to the whole.

**265.** B, D, E. ax.pie sizes wedges by the values given, explode offsets each wedge radially by the listed fraction (only the last one here), and labeldistance below 1 places the labels inside the circle. explode does not change a wedge's share, and wedges are drawn in the order of the data.

**266.** A, B, E, F. The notebook explains that squarify's tiling algorithm creates a rectangle for each item sized by its quantitative value and that the rectangles fill the total area. The Seaborn palette is just a list of colours, the empty tick lists hide the meaningless axes, and the plot is drawn on the Axes passed with ax=. A single call gives one tier only.

**267.** A. The notebook states that adding hierarchy involves nested calls to squarify to subdivide each rectangle. hue= is a Seaborn argument, rows= and columns= belong to the waffle chart, and pies are unrelated to the tiling.

**268.** B. The grid has rows x columns = 30 x 26 = 780 squares, which are shared out among the categories in proportion to values. 56 would be rows + columns, and 100 or 300 are grid sizes from other examples, not this call.

**269.** A, B, D, E. The notebook passes the grid size with rows= and columns=, the counts with values=, the country codes with labels= and an existing Axes with ax=. cmap_name='Set3' chooses the colour map, and the values here are raw athlete counts, not percentages.

**270.** A, B, C. Each set holds the athlete IDs of one Games, the overlap is the intersection (IDs in both sets) and the remainder of each circle is the IDs found only in that Games. Countries are not part of these sets, and the two sets can be any size.

**271.** B. The notebook uses venn2 for two sets and venn3 for three, passing the sets as subsets=, the names as set_labels= and an existing Axes with ax=. ax.pie and squarify.plot expect numeric sizes and draw part-to-whole charts, not intersections.

**272.** A. A Python set keeps unique values, so an athlete with several event rows contributes one ID, the same count as after drop_duplicates(). Sets are unordered, and the 2012 set is built from 2012 rows only; the overlap with 2016 is found later by the Venn diagram.

**273.** C. The lecture notes tree maps are better than sunburst charts for showing many parts to the whole, and shows tier 1 groups subdivided into tier 2 rectangles. The sunburst option also reverses parent and child, a pie with hundreds of slices is unreadable, and a Venn diagram shows intersections, not shares.

**274.** D. The first argument of ax.pie is the numeric sizes of the wedges and labels= gives the text for each wedge, so the counts go first and the country codes go to labels=, as in the notebook. Passing the country codes as sizes cannot work because they are not numbers, and explode= is the outward offset of each wedge.

**275.** A. The slide puts a horizontal bar chart of the 20 countries (ticked) beside the 20-slice pie (crossed) and notes bar charts may be better for comparing many items; ax.barh(labels, values) draws horizontal bars. Moving the pie's labels does not fix the angle problem, and a histogram or box plot would show the distribution of the counts, not one bar per country.

**276.** C. value_counts() counts how many times each distinct value occurs, so it lists each athlete ID with its number of rows, most frequent first. The notebook uses it to show that athletes appear more than once, which is why duplicates are dropped before counting athletes per country.

**277.** D. title= takes a dictionary of title settings: 'label' is the title text and 'loc': 'left' left-aligns it, the same idea as a Matplotlib title with loc='left'. The category names for the legend come from labels=, not from title=.

**278.** C, D, E. The notebook notes that matplotlib_venn creates Venn diagrams and plots them onto a Matplotlib Axes, and that an existing Axes can be passed as an argument; ordinary Axes methods such as set_title then apply. The sets contain athlete IDs, so the diagram is about shared athletes, not medals.

**279.** B. explode gives the outward offset of every wedge, so it must have the same length as the data; the lecture's call lists eight zeros followed by 0.1 for the nine wedges. Fractional offsets are normal, and labels= with a DataFrame column together with explode= is exactly what the notebook uses.

**280.** A. squarify.plot takes the numeric sizes first and the text for each rectangle through label=, mirroring the sizes and labels= of ax.pie. Swapping the two would hand country codes in as sizes, make_waffle draws a waffle chart of unit squares, and venn2 draws set intersections.


## L9 Visualization design process

**281.** C. The lecture treats the process as a framework for thinking and decision-making that must adapt when requirements, data or direction change. That matches the quote: the plan itself may not hold, but the act of planning is what lets you respond. Following a plan rigidly or skipping planning both contradict the slides on adaptability and on avoiding chaotic working practices.

**282.** D. The black arrows give the forward order and the blue arrows show iteration: experimentation can send you back to wrangle more data or to rethink the original curiosity. The process is neither strictly linear nor unordered. Going back is a normal part of the work, which the adaptability slide repeats with its 'revisit decisions' and 'redo activities' arrows.

**283.** A, D, E, F. The slide lists four constraints you will always have: shortcomings in data, deadlines or time restrictions, technical limitations, and audience knowledge of the subject. A shortage of chart types is not mentioned, and revisiting decisions is something the lecture encourages, not forbids. The same slide adds that there are still good solutions and bad solutions.

**284.** A. The slide is headed 'Process is a framework of thinking and decision-making' and says it is not a set of instructions that are followed without thought. A checklist or template that removes judgement is the opposite of that. Stakeholder sign-off is not what the slide describes.

**285.** A, B, E. The slide gives three benefits: manageable chunks tackled in the right order, avoiding chaotic working because great solutions do not happen by chance, and the point that quality decision-making separates successful from failed visualizations. It never promises a compromise-free result, since the lecture says perfect does not exist. Postponing the audience contradicts the brief and relevancy sections.

**286.** B. The slide numbers the stages 1 to 4: formulating your brief, working with data, establishing your editorial thinking, developing the design solution. Editorial thinking comes after working with the data, because you need analysis results before you can decide the story. The design solution is last because it implements and delivers what was decided.

**287.** A, C, E. The slide pairs the brief with planning, defining and initiating; working with data with gathering, handling and preparing; editorial thinking with defining your story and what you will show; and the design solution with implementing and delivering. The two wrong options swap descriptions between stages.

**288.** A, B, D, E. The six elements are: reduces the randomness of your approach, adaptability, time management, documentation, discipline, and reflecting on your process. Perfectionism runs against the lecture's point that perfect does not exist, and automation is not mentioned.

**289.** A. The slide says the number of things to consider can be overwhelming, and that following an approach breaks key stages into a connected system of thinking that helps progress your work, maintain cohesion and incrementally lead you to a solution. It helps you answer how to start and how to know you have finished; it does not remove those questions. It is also not a rule set that replaces judgement.

**290.** C. The adaptability slide says a good process cushions the impact of revised requirements, additional data that emerges, or a shift in creative direction, and provides direction when there are changes, avoiding chaos. The ability to pivot, revisit decisions or redo activities is accommodated. Nothing in the lecture says to restart from scratch, freeze the plan, or refuse new data.

**291.** D. The slide calls time management the essence of good planning and a successful project and says following a process will help anticipate how much time to allocate to different activities. Activities do not take equal time, deadlines remain (you 'sink or swim' as one approaches), and leaving design to the end is the kind of scramble a process is meant to prevent.

**292.** A, B, D, F. The attribution list on the slide is: dataset name, source/link, author/organization, date accessed, and license/usage terms. Row counts and chart types are not part of an attribution.

**293.** A, C, E. The slide recommends keeping notes and sketches, recording data sources, logging assumptions, writing the plan, noting goals and next steps, and keeping track of your thinking throughout. These records become guideposts to reach the finish line. Deleting sketches and documenting only at the end both go against 'keep track of your thinking throughout'.

**294.** B. The discipline slide says 'Do not be stubborn. Don't fall victim to the sunk cost fallacy'. Continuing because of effort already spent is exactly that fallacy. The other terms are real concepts but are not the ones the lecture uses here.

**295.** A, C, E. The slide says a process avoids scrambling when a design hits a dead end, and gives two rules: do not be precious (learn to kill what is not working) and do not be stubborn (sunk cost fallacy). It adds that continuing to put time and energy into a design that is not working will prohibit you from pursuing other ideas. Clinging to a first idea or to a draft is the opposite of this advice.

**296.** B, D, E. The reflection slide asks what worked well, what you would do differently, and says that if part of the process does not work for you, just change it. It also says to learn from others, including discussing with peers and mentors, and to use reflective learning to find your process. Reflection is presented as routine, not something reserved for failures.

**297.** B. The slide says visualizations are not created just because the data is present; they are created to tell the story contained in the data, and there is a need to hear that story (the why). The slide's note that data alone does not justify a visualization rules out making a chart just because data is available. The brief starts from the originating curiosity, not from a chart looking for a purpose.

**298.** D. The lecture notes that the curiosity is sometimes not your own and the requested chart may not be the way to answer the real need. It says to understand the root desire so you develop the correct solution, not just meet the expected one: do not just ask what they want, also ask why they want it. Blindly building, refusing, or showing off a fancier chart all skip that step.

**299.** A, D, E. The project circumstances slide asks: who are the people involved, what constraints are you working under, and what are your deliverables. Palette and library choices are design-solution details, not circumstances of the project.

**300.** C. Stakeholders are defined as people who have a vested interest in the project and its outcomes. The people who view and use the visualization are the audience, and those who work with you to create it are team members. Data collectors are not one of the three groups on the slide.

**301.** A, C, D. Under audience the slide lists differing domain knowledge and technical expertise, differing needs and interests, and using the visualization to learn, decide or act. Defining goals and success criteria and providing resources are listed under stakeholders. Collaborating on ideas, analysis and design is listed under team members.

**302.** A. Branding or style guidelines, accessibility (for example colour vision deficiencies and readability) and space or size limitations (slide, poster, screen) are all listed under design constraints. Timescales cover deadlines and time available, pressures cover stakeholder demands, budgets and regulation, and technological covers software, hardware, platforms and data privacy.

**303.** A, C, E, F. The technological column lists available software and tools, data format and quality, hardware limitations, platform requirements, security and data privacy restrictions, and integration with existing systems. Stakeholder expectations belong to pressures and time for review belongs to timescales.

**304.** B. The frequency question covers one-off, recurring (monthly, quarterly, annual), real-time or regularly updated, and ongoing work. Setting is about the context where the work is seen, medium is about the format it is displayed in, and the count question is about the number and type of outputs.

**305.** D. The editorial perspective slide is headed 'It's about deciding what you will show, not how you will build it.' How to build it belongs to the later design-solution stage. Software and approval are not what editorial thinking refers to.

**306.** A, B, E. The three steps are identify key messages, choose what to include, and keep it focused. The slide says you can rarely show everything and should edit out less important details so the visualization stays clear, relevant and impactful. Showing everything, or choosing a chart before a message, contradicts that.

**307.** A, C, E. The slide defines angle as the viewpoint or story you take, frame as the boundaries and context you show, and focus as the key part of the data you highlight. The two wrong options attach a correct definition to the wrong term.

**308.** A. Framing is deciding what to include and what to leave out: which items (all or top 10) and what axis scale (whether to exclude outliers). The slide states that the key motive of proper framing is to remove clutter. Focus is about emphasis on chosen items and angle is about which analysis or story to present.

**309.** C. Focus is the emphasis placed on certain items, achieved with colour, size or annotations so that some elements have more importance than others. Both versions include the same ten bars, so the frame has not changed, and the analysis is the same, so the angle has not changed either. The lecture labels the first version 'No focus (everything looks the same)'.

**310.** A. The focus slide ends with the pair: framing is about balancing the clutter of your content, focus is about balancing the volume of your chosen content. Framing controls how much is in the chart; focus controls how loudly each included item speaks. The option that swaps the two words is the usual slip.

**311.** C. The angle is choosing what you will show that best supports the understanding required for the story. The slide admits it can be hard to narrow down the multiple angles (analyses) that are interesting, and the holiday-photo line says you should narrow them anyway. Showing everything is the opposite of the advice.

**312.** B. The summary slide labels the bar chart as the angle to show the income disparity between the top earner and the rest, and the photo grid as the angle to show that there are no females in the top 100. Same dataset, two angles, two stories. Neither is wrong; each serves a different curiosity.

**313.** A, C, D. The lecture says your goal is to create something relevant, meaning useful to your audience, and that relevancy is your why, connecting to the originating curiosity. The test is 'Does this visualization help answer the original question?' It states outright that just turning data into a visualization has no relevance.

**314.** D. The slide marks the first kind of chart as having no relevance, because it just shows the data with no clear connection to a question, and the second as relevant, because it directly answers the question. Relevance comes from the link to the originating curiosity, not from how much data is displayed. Grouping the small products into Others is a framing choice that serves the question.

**315.** B. The two circles are 'What is useful for your audience to understand?' and 'What is possible for you to show?', with relevancy written in the overlap. The other pairings mix in constraints or personal interest, which are not what the diagram shows.

**316.** A. The phases are numbered 1 perceiving (notice and see the visual elements), 2 interpreting (make sense of what they mean) and 3 comprehending (draw higher-level insights and connect to the bigger picture). The slide sums it up as moving from seeing the data, to making sense of it, to gaining meaningful insights.

**317.** B, C, D. Perceiving asks: what do I see, what data is shown, how is the data represented, and what features are observable. 'Which are unexpected?' is an interpreting question. 'What does it mean to me?' and 'What do I now do with this?' are comprehending questions.

**318.** D. Comprehending questions are personal: what does it mean to me, what have I learned, what do I feel, what do I now do with this. 'What features are observable?' and 'How is the data represented?' are perceiving questions, and 'Which are important?' is an interpreting question.

**319.** C. Describing what is seen, what data is shown, how it is represented and which features are observable is perceiving. Interpreting means making sense of what those features mean, and the lecture notes that the audience's knowledge of the subject affects how they interpret a visualization. Without subject knowledge this viewer is stuck before interpretation.

**320.** D. The line appears in the comprehending phase with the note 'different viewers, different perspectives'. Comprehension is what the chart means to that particular viewer, so the same chart lands differently for different people. It is not a statement about chart types, accuracy or colour.

**321.** C. The slide says you have limited control over how a viewer comprehends your visualization (how they take meaning to themselves), but you do have control over how they perceive and interpret it. Design choices shape what is seen and how it is read; what it means personally is up to the viewer.

**322.** B. Experience asks what kind of experience you want the viewer to have, exploratory or explanatory. Tone asks how you want the viewer to engage, reading (analytical, factual, detail-focused) or feeling (emotional, intuitive, impactful). Angle and frame are editorial decisions, and medium and setting are deliverable questions.

**323.** A, C, D, E. Explanatory visualizations are characterized by an observation or take-away message, guide viewers with a focus on specific elements, are for when you have something to say, and are what most of your visualizations will be. Putting the interpretation on the user and assuming a better-equipped audience are features the lecture gives to exploratory visualizations.

**324.** A, C, E. The lecture says exploratory visualizations focus on helping the viewer discover and form their own interpretations, put the responsibility for interpreting on the user, may not indicate what is significant or have a defined conclusion, and often rely on interactive elements. A single take-away message reached through guided focus is the mark of an explanatory visualization.

**325.** A. This is the lecture's own example of an exploratory visualization: an interactive dashboard that lets users explore the data and find their own insights. There is no stated conclusion and the interpretation is left to the user. Feeling and reading are tones, not experiences, and the dashboard has no guided take-away, so it is not explanatory.

**326.** C, D, E, F. A reading tone makes it easy to determine the magnitude of and relationships between values, answering 'What is the size of that value?'. The lecture says most of your visualizations will have this tone and that it is ubiquitous in scientific and analytic plots. At-a-glance impressions and imprecise concepts describe the feeling tone.

**327.** B. The lecture uses this choropleth as its feeling-tone example: it gives an at-a-glance sense of the overall pattern even though exact values are not the main focus. A reading tone would make magnitudes easy to determine, which a colour-shaded map does poorly. Exploratory and explanatory are experiences, not tones.

**328.** B, C, E. The feeling-tone slide says sometimes you don't want to just view the subject through its data, and that there may be strong emotions attached to the story or it relates to inherently imprecise concepts. Comparing exact magnitudes and answering 'what is the size of that value?' are what a reading tone is for.

**329.** C. An explanatory visualization is characterized by an observation or take-away message, and viewers are guided to it by a focus on specific elements, which is what the two annotations do. Nothing is removed from the chart, so the frame is unchanged, and the axes still let values be read. An exploratory chart would leave the interpretation to the user.

**330.** D. The tree-ring piece follows the feeling-tone slide: it imparts a general sense of the major patterns, and the subject carries emotion and is not viewed just through precise values. A reading tone would make magnitudes easy to determine, which rings do not. Filtering by the viewer is a feature of an exploratory experience, not of a tone.


## L10 Flow plots

**331.** A. The flow plots slide shows a Sankey diagram and a chord diagram. Radar and polar plots are the radial designs of Lecture 11, strip and swarm plots are distribution plots from Lecture 12, and treemaps and sunbursts are hierarchy and part-to-whole charts in the recap.

**332.** C, D, E. The recap lists treemap, waffle and sunburst under hierarchy and again under part-to-whole, which also holds pie and donut. Dendrogram and Venn diagram are shown only under hierarchy, and donut only under part-to-whole.

**333.** C. The slides annotate both Minard's map and the energy diagram with 'thickness proportional to flow value'. Link length depends only on layout, and colour is used to tell flows or nodes apart, not to encode magnitude.

**334.** A. The slide marks nodes and flows on the map and notes that thickness is proportional to value; the value here is the number of men, from about 422,000 at the start to 100,000 at Moscow and 10,000 at the end. Temperature is shown in a separate line chart beneath the map, and distance is carried by the map itself.

**335.** D. The slide labelled 'original Sankey diagram' shows the thermal efficiency of steam engines (1898), with energy as the flowing quantity. The army losses are Minard's map, which the lecture shows as an earlier example of the same idea, and migration is the chord diagram example.

**336.** B, C, D. The handwritten notes on the slide read 'thickness proportional to flow value', 'two-sided parallel display' (inputs at time 1, outputs at time 2) and 'should try minimizing crossing of flows'. The slide does not say that colour must encode the value, and nothing is said about alphabetical order.

**337.** C, D, E. The slide says that in Matplotlib Sankey diagrams are created layer by layer using the Sankey class, and the notebook adds each layer with .add() and connects it with prior= and connect=. An adjacency matrix is the input for the chord diagram library, and (source, target, value) tuples are the input for SankeyFlow.

**338.** B. The notebook imports the class with 'from matplotlib.sankey import Sankey'. SankeyFlow is a separate library, which the notebook imports as 'import sankeyflow' and uses as sankeyflow.Sankey. mpl_chord_diagram provides chord_diagram, not a Sankey class.

**339.** D. The notebook explains that flows is a list of inflow and outflow sizes where positive numbers are inflow and negative numbers are outflow. Whether a flow points up, down or sideways is set separately with orientations=, not by the sign.

**340.** A, B, D. intersection keeps IDs in both sets, and A.difference(B) keeps IDs in A that are not in B. So a is the continuing group, b is the 2008 athletes who finished, and c is the notebook's incoming12. a + b equals the size of athletes2008, not athletes2012, and difference is not symmetric.

**341.** C. The continuing flow is everyone who competed in both 2008 and 2012, whatever they did in 2016: 2,295 + 1,286 = 3,581. That is the value the notebook checks when it connects -3581 on the 2008 layer to +3581 on the 2012 layer. The 303 athletes who skipped 2012 do not continue into the 2012 layer.

**342.** B. The notebook says that since the numbers are large (about 10,000), the size of the Sankey diagram is reduced using the scale parameter with a value of 0.001. It is a scaling factor applied to the flows for drawing, not a rounding rule or a line width.

**343.** A. In the notebook's convention positive numbers are inflows and negative numbers are outflows, so the list should be [incoming08, -1 * out_continue08, -1 * outgoing08]. scale=0.001 and ax=ax are used exactly this way in the notebook, and orientations has one entry per flow, which is three here.

**344.** A, B, E. The notebook lists the orientation values as 0 for a left or right input or output, 1 for a flow to or from the top, and -1 for a flow to or from the bottom. With [0, 0, 1] the first two flows are horizontal and the third, 'Completed', goes up. Passing ax=ax connects the diagram to the existing Axes, and scale only resizes the drawing.

**345.** A. prior= gives the index of the layer to connect with (the first layer added is index 0). connect=(prev, this) names which flow of the prior layer joins which flow of the current layer; here the second flow of the 2008 layer (-3581, continuing) meets the second flow of the 2012 layer (+3581).

**346.** B. prior=1 selects the second layer added (2012), and connect=(2, 1) joins that layer's flow at index 2 to this layer's flow at index 1. The notebook describes it as connecting the third flow of the second layer to the second flow of this layer. Indices start at 0, which is why (2, 1) means third and second.

**347.** D. The notebook checks that the number leaving 2008 and continuing to 2012 is the same as the number entering 2012 from 2008 (3581), one as a negative outflow and the other as a positive inflow. The indices need not match: the third layer uses connect=(2, 1).

**348.** C. Every Matplotlib Sankey cell in the notebook ends with sankey.finish(). draw(ax) is the SankeyFlow method used later in the same notebook, which is why the two are easy to mix up. connect is an argument of .add(), not a method call.

**349.** D. The notebook notes that the diagram has neglected the flow of athletes that competed in 2008 and 2016 but did not compete in 2012, and that more flow elements would have to be added to the first and third layers to include it. The other groups all appear as Start, Continue or Finish flows.

**350.** B. Each variable is a set of athlete IDs for one Olympics, and venn3 draws the three overlapping circles with the counts in each region. The notebook uses it to read off, for example, the 2,295 athletes in 2008 and 2012 only and the 1,286 in all three, before turning the same counts into Sankey flows.

**351.** A, C, E, F. The slide note says SankeyFlow has a simpler API than Matplotlib but is restricted to left-to-right flows. The notebook calls the Matplotlib route cumbersome and manual, and says SankeyFlow can automatically determine the nodes. SankeyFlow draws into a Matplotlib Axes with s.draw(ax), and the tuple input belongs to SankeyFlow, not to Matplotlib's class.

**352.** A. The notebook says SankeyFlow needs a list of the flows: the source of each flow arrow, its target and its value, and builds it with pandas as (source, target, value) tuples. A square matrix is what the chord diagram takes, and signed flow lists are what Matplotlib's Sankey.add() takes.

**353.** C. The notebook creates the sankeyflow.Sankey object from the flows and then calls s.draw(ax) to plot it on the Axes. finish() and add() belong to Matplotlib's own Sankey class, which is the mix-up this question tests.

**354.** A. The slide shows 'Donut + Sankey = Chord', and the notebook says chord diagrams are like Sankey diagrams embedded inside donut charts that show the flow between each item of the donut. The other combinations are not from the lecture.

**355.** B, C, E. The notebook says the chords are represented by a matrix of fluxes that is basically a lookup table, with each row an item in the donut, and the slide labels the A to D table 'adjacency matrix'. Tuples are the SankeyFlow format and signed flows are the Matplotlib Sankey format.

**356.** D. The notebook points out that the items for the chord diagram (the continents) have been loaded as the index, so the body of the DataFrame is the square table of fluxes that chord_diagram() needs. index_col moves the column into the index; it does not sort, drop or split the data.

**357.** C. Every chord_diagram() call in the notebook passes names=df.columns, which supplies the region names for the items around the circle. hue= is a Seaborn argument, and set_labels= is the venn3 argument used earlier in the notebook.

**358.** A, D. The notebook says that in the default diagram the chords are bidirectional, each representing the flow to and from each pair of regions, and that the chords can be separated to be in one direction only using directed=True. Self-chords stay, and the default version draws chords without any extra argument.

**359.** A, B, C, E. The notebook says the diagram is plotted onto an existing Axes through ax=, that cmap= and chord_colors= specify a colour map for the items and chords or a list of specific chord colours, and that pad= sets the separation between items. Chord thickness comes from the data, and names= gives the item labels.

**360.** B. The notebook says some chords are connected to themselves and gives the example that about half of Asia's migration is internal within Asia, representing movement between Asian countries. They are real flows on the diagonal of the matrix, not artefacts.

**361.** A, B, E. The diagram's own notes say the chords are directed, that thickness encodes the percentage of respondents that switched between two brands, and that the diagram reveals asymmetries: a tapered chord means more respondents switched to one brand from the other than vice versa. Arc lengths differ by brand, and colour identifies a brand, not a year.

**362.** A. This is the notebook's own example: a square table of flows between and within regions drawn as a chord diagram, where each chord shows the flow for a pair of regions and self-chords show movement within a region. Sunbursts and treemaps show hierarchy or part-to-whole, and Venn diagrams show set overlap, not flow.

**363.** C. The lecture shows exactly this as a Sankey diagram (Canadian energy flow, 2024) and the notebook re-creates it with SankeyFlow. Stages are nodes and the thickness of each link is proportional to the flow. The other charts cannot show quantities moving through several stages.

**364.** A, B, C, F. Each .add() call describes one layer: flows= holds its signed inflows and outflows, and orientations= and labels= supply one direction and one text label per flow. prior=0 is the index of the first layer added, and connect=(1, 1) refers to flow indices, joining 'Continuing' on the first layer to the second flow of the new one, not 'New' to 'Start'.

**365.** A, D, E. The first two values are positive (inflows) and the last two are multiplied by -1 (outflows). difference keeps IDs in the first set that are not in the second, so incoming12 is the new athletes and outgoing12 is those who did not go on to 2016; intersection keeps IDs in both sets. in_continue12 is the 3581 that must match the continuing outflow of the 2008 layer.

**366.** A, D, E. Matplotlib's Sankey is built layer by layer from lists where positive numbers are inflows and negative numbers are outflows. SankeyFlow takes the flows as (source, target, value) tuples and can work out the nodes itself. chord_diagram() takes the matrix of fluxes, which the slides call an adjacency matrix.


## L11 Radar and polar plots

**367.** B, E, F. The slide lists scatter, line and bar plots as Cartesian designs, and pie, sunburst and chord charts as radial designs. Radar and polar plots are then introduced as two more radial designs.

**368.** B. The slide gives r = sqrt(x^2 + y^2) and theta = arctan(y / x): r is the distance from the origin and theta is the angle from the x axis. The other options change the distance formula or the angle formula.

**369.** D. The radar plot slide places category i on a spoke at angle (i / n) x 360 degrees, plots its value y_i as the radial distance, and joins the points into a closed shape. Slices with value-proportional angles describe a pie chart, rings describe a sunburst-like design, and arcs with chords describe a chord diagram.

**370.** C. (2 / 8) x 360 = 90 degrees. 45 degrees is the spacing between neighbouring spokes (index 1), 180 degrees would be index 4, and 72 degrees is the spacing for 5 categories.

**371.** A, C, E. In a radar plot each category has a spoke and the value is the radial distance, so further out is higher and one shape lying outside another means a higher score on that spoke. The spokes are evenly spaced, so the angle between them carries no data, and the lines between spokes only connect the points.

**372.** B. The notebook says 'The day of week is periodic, so a radar plot may be a good choice.' Sunday is followed by Monday, and a circle shows that wrap-around. The counts are not parts of a whole, and nothing is said about compressing a wide range.

**373.** A. Hour of day is periodic, and on a circle the end of the day joins the start, so the daily rhythm shows as one closed shape. The Cartesian line chart shows the same two peaks, and compares the semesters just as well, but cuts the cycle at midnight. Radial distance is not a more precise encoding than height.

**374.** D. The polar plot slide turns each bar into a wedge at the category's angle with radius y_i. Joining points on spokes with a line is a radar plot, and slices whose angles encode values are a pie or donut chart.

**375.** C. Area is proportional to y squared, so doubling the value multiplies the area by 2 squared, which is 4. A reader who judges by area will see the larger value as more than twice as big, which is the distortion the slide points out. Twice the area would hold only if area were proportional to the value itself.

**376.** B. With y0 = 1 the areas are 1 x (1 + 2) = 3 and 2 x (2 + 2) = 8, a ratio of 3 to 8, about 1 to 2.7. That is closer to the true 1 to 2 ratio of the values than the 1 to 4 ratio without a hole. 4 to 9 is the ratio of the outer radii squared, which forgets to subtract the hole.

**377.** D. In a polar plot the category sets the angle (here the hour) and the value sets the radius (here the collision count), so longer wedges mean more collisions. The angular position only says which hour the wedge belongs to.

**378.** A. The slide says there are no intrinsic radar or polar plotting functions in Matplotlib or Seaborn; instead you specify the coordinate system to be polar. The notebook then reuses ordinary functions (sns.lineplot, ax.bar) on polar Axes.

**379.** A. The notebook says the coordinates can be specified to be polar using subplot_kw=dict(projection='polar'), which hands the projection to the Axes that plt.subplots creates. The slide shows the same choice as projection = rectilinear (the default) versus projection = polar. The other options are not how the notebook, or Matplotlib, selects a projection.

**380.** B. The slide labels the two options as projection = rectilinear (default) and projection = polar. Without subplot_kw=dict(projection='polar') the Axes is an ordinary Cartesian one.

**381.** C. Matplotlib's polar Axes expect angles in radians, where 0 to 360 degrees is 0 to 2 pi. Dividing the day number by 7 gives the fraction of the way round, and multiplying by 2 pi turns that into radians. The count column is untouched and supplies the radius.

**382.** D. The notebook stresses that angles are specified in radians, so the factor should be 2 * 3.14159, not 360. Dividing by 7 is right: seven evenly spaced days leave a gap that brings Sunday back round to Monday. The notebook itself uses sns.lineplot on polar Axes and writes subplot_kw both as dict(...) and with braces.

**383.** B. dt.dayofweek returns the day of the week as an integer with Monday = 0 and Sunday = 6, which is why the notebook later labels the seven ticks 'Mon' to 'Sun' in that order. It works here because publish_time was parsed as a date with parse_dates.

**384.** B, C, E. On polar Axes x is the angle and y is the radius, so the x tick calls control the angular ticks and their labels, and set_ylim controls the radial range. The list comprehension gives the seven angles 0, 1/7, ..., 6/7 of a full turn in radians.

**385.** A. The notebook says the line does not complete the circle because this connection is not included in the data, and that we need to explicitly include the next data point in the sequence, which in practice means repeating the first data point. Nothing is wrong with lineplot, the limits or the units.

**386.** D. Row 7 does not exist yet, so the first line appends a copy of row 0 (Monday). The copy still has angle 0, so the second line sets it to 2 pi, a full turn, which is the same position on the circle reached by going all the way round. The original seven rows are unchanged.

**387.** C. The slide's polar Axes show 0 degrees at the right with 90 degrees at the top, so angles increase counter-clockwise. The notebook confirms this when it remarks that it may make sense to reverse the ordering so the days progress clockwise instead of counter-clockwise.

**388.** B. The notebook says Seaborn's bar plot function does not work well with polar coordinates, but the built-in Matplotlib bar plot works well, and uses ax.bar(df_nba['angle'], df_nba['count']). lineplot would give a radar chart, not bars, and swapping x and y in sns.barplot keeps the function that does not work well.

**389.** A. The notebook builds its radar charts with sns.lineplot on polar Axes, where the points on the spokes are joined by a line, and builds its polar chart (circular bar plot) with ax.bar on polar Axes. Neither call produces a pie chart or a chord diagram.

**390.** A, D, E. The notebook says many functions work like usual as long as you remember the data is angle and radius, that a number of functions will not work like usual, and that polar plotting is poorly documented and very much a manual process. Only some Seaborn functions work (lineplot does, barplot does not work well), and the loop has to be closed by repeating the first point.

**391.** C. Values as radial distances joined into a closed outline is a radar plot, which the notebook builds with a line plot on polar Axes and closes by repeating the first data point. A polar plot would use bars, not a joined line, and neither pie charts nor chord diagrams show values as distances from the centre.

**392.** D. drop_duplicates leaves one row per video (per channel and weekday), groupby forms a group for every channel and weekday pair, count() counts the video_id values in each group, and rename calls that column 'count'. The result is the table the radar charts are drawn from, after filtering to one channel such as NBA.

**393.** D. The coordinate system belongs to the Axes, and plt.subplots() creates rectilinear Axes by default. The notebook makes the same lineplot call draw a radar chart simply by creating the Axes with subplot_kw=dict(projection='polar'). The plotting function, the units and the tick calls do not change the projection.

**394.** A, B, E, F. The notebook states that in polar coordinates Matplotlib will treat x data as the angle (called theta) and y data as the radius, and that angles are specified in radians, so 0 to 360 degrees is 0 to 2 pi (about 6.28). So 'angle' positions each point around the circle and 'count' sets its distance from the centre.

**395.** A, B, D. Without a hole the wedge area is proportional to y times y. With an inner radius y0 it is the outer area minus the hole, (y + y0)^2 - y0^2, which expands to y(y + 2 y0). The extra 2 y0 term grows only linearly with y, so area no longer scales purely with the square of the value.

**396.** C, D, E. Nightingale's diagram is the classic polar area (coxcomb) chart and follows the lecture's polar plot slide: one wedge per month, all with the same angle, with blue, red and black wedges for the causes of death each measured from the centre as the common vertex. Value-proportional angles would make it a pie chart, and a joined outline would make it a radar plot.

**397.** A, B, E. pd.concat puts the rows of both tables into one DataFrame, and hue='channel_title' makes lineplot draw one coloured line per channel. There is only one Axes, so the result is one radar chart with two outlines; nothing is summed.

**398.** A, C, E. The notebook says some Seaborn functions work with polar coordinates and line plots are one, that Seaborn's bar plot function does not work well with polar coordinates, and that the built-in Matplotlib bar plot works well. That is why the radar charts use sns.lineplot and the polar chart uses ax.bar.

**399.** A, B, E, F. Both designs come from a bar chart whose categories are spread around a circle with the value as the radial distance. The radar plot joins the points into an outline, while the polar plot keeps a wedge per category. Value-proportional angles belong to pie charts, and the lecture shows radar plots with two outlines (Canada against a regional average, two semesters, two channels).


## L12 Rug, strip, swarm, boxen plots

**400.** C. The slide says each data point is represented by a small tick or short line, and the notebook says rug plots show the location of data using small ticks along a quantitative axis. Bars per bin describe a histogram, a smooth curve a KDE, and quartile boxes a box plot.

**401.** B, C, E, F. The slides give 'barcode plots' as another name and say rug plots are usually found along the bottom and paired with other distribution plots. The notebook adds that there is no meaning to the height of the tick marks; they only reference the location of individual data values. They add information to another plot; they are not a replacement for it.

**402.** B. Both calls share the same Axes, so the rug plot's ticks are added along the price axis under the violin, showing where the individual prices fall. Dots inside the violin would need a strip or swarm plot, and without y= or hue= the violin is not split by brand.

**403.** A. The & operator keeps rows where both conditions hold: year equal to 2013, and brand in the list given to isin. Including all BMW and Hyundai cars from other years would need the | (or) operator.

**404.** C. The notebook says rugplot() works with hue= and palette= just like other Seaborn plotting functions, so hue assigns a colour to each brand. Tick height has no meaning, and both calls draw on the same Axes.

**405.** B. The notebook says they show the quantitative values for the data points for a single variable, rather than two variables as in a regular scatter plot. Every data point is drawn, so they are not one point per category, and no dimensionality reduction is involved.

**406.** D. The slide says random noise (jitter) is added to avoid overlapping points, and the notebook says the height has no meaning and is only added for visual clarity. Nothing about frequency, a second variable or order is encoded in the vertical position.

**407.** A. The notebook says the height of the spacing can be adjusted using jitter= and calls sns.stripplot(x='price', data=df_cars, jitter=0.05). alpha sets transparency and bw_adjust belongs to kernel density plots; spread is not the argument the notebook uses.

**408.** B, C, D, E. Both are 1D scatter plots. The strip plot uses random jitter, which reduces overlap but does not remove it, while swarmplot() creates a strip plot where all the points are spaced so they avoid overlapping, more evenly above and below the baseline. The notebook says of both that the height has no meaning.

**409.** A. Random jitter with overlapping points is the strip plot. Points arranged so they do not overlap, spread evenly above and below a baseline, is the swarm plot, and the pile-up makes the shape of the distribution visible. A rug plot uses ticks on the axis and a boxen plot draws boxes, not dots.

**410.** C. The notebook says swarmplot() will create a strip plot where all the points are spaced so that they avoid overlapping each other. stripplot uses random jitter, so points can still overlap; rugplot draws ticks along the axis; boxenplot draws boxes at quantiles.

**411.** A, B, C, F. The notebook says multiple categories can be plotted by giving both x= and y=, so y='brand' gives one swarm per brand along the price axis. hue= colours the points by transmission using the palette named in palette=. Each point is still one car, and point size is not used.

**412.** B. The slide says multiple categories are represented using multiple strips, and the notebook says this is done by specifying both an x= and a y=. With brand on y there is one strip per brand, and every car is still drawn as its own point.

**413.** D. Each spell is a category with its own strip, and each mention is a point placed along one quantitative axis (position in the text), which is the lecture's strip plot with multiple strips. There are no boxes, density shapes or spokes in the description.

**414.** A. Stacking points so none overlap, evenly around a baseline, is a swarm plot, and the lecture uses this Chicago income graphic as its example. Because nothing is hidden by overlap, where the points pile up shows the shape of each distribution. Rug tick heights carry no meaning, and boxen plots draw boxes, not individual points.

**415.** A, C, D, E. The notebook introduces boxen plots (enhanced box plots), also called letter-value plots, as a modification of box plots that adds additional boxes at further quantiles. The slide says they convey more information about the shape of the distribution, particularly in the tails. Drawing every observation is what strip and swarm plots do.

**416.** C, D. The notebook says boxen plots work well for distributions that have a large number of data points, or that have a narrow inter-quartile range compared to the full range of the distribution. Its example is all car prices, where an ordinary box plot gives a thin box and a great many 'outlier' points.

**417.** C. 1 - 2^(-3) = 1 - 1/8 = 0.875, so box 3 encompasses 87.5% of the data. 75% is box 2 and 93.75% is box 4. Each new box adds half of what was left outside the previous one.

**418.** D. For i = 2, 2^(-3) = 0.125, so the box runs from the 12.5th to the 87.5th percentile and covers the middle 75% of the data. The 25th to 75th percentiles are box 1, the ordinary box, and the 6.25th to 93.75th are box 3.

**419.** B. k_depth= controls the number of boxes, and 'full' means draw all boxes. Leaving out the last 5 to 8 data points is the 'tukey' setting. Box width is controlled by width_method=, which here is 'exponential'.

**420.** A, B, D. The notebook gives tukey (boxes except for the last 5 to 8 data points), proportion (draw up to 0.7% of the data), trustworthy (boxes as long as the 95% confidence interval of each quantile does not overlap the next) and full (draw all boxes). Box width is the job of width_method=, not k_depth=.

**421.** B. The notebook says width_method= controls the width of the boxes (exponential, linear, area) and k_depth= controls the number of boxes (tukey, proportion, trustworthy, full). jitter= belongs to stripplot, and hue= and palette= control colour grouping.

**422.** C. The slide concludes that boxen plots convey more information about the shape of the distribution, particularly in the tails. With large samples an ordinary box plot marks many legitimate tail values as individual outliers, which says little about how the tail is shaped. The notebook recommends boxen plots for large numbers of data points, not small samples.

**423.** A, B, E. rugplot draws ticks, stripplot draws a jittered 1D scatter plot, swarmplot draws a 1D scatter plot with non-overlapping points, and boxenplot draws the letter-value plot. A smooth density curve is a KDE plot, and stepped boxes belong to the boxen plot.

**424.** B, C, E. The notebook's summary says all of these use the same API syntax as other Seaborn calls, and it shows hue= with both rugplot() and swarmplot(). jitter= adjusts the height of the spacing in a strip plot. A boxen plot draws boxes, not points, and rug tick height has no meaning and is not set from a y variable.

**425.** D. This is the notebook's own example: boxen plots work well for a large number of data points or a narrow inter-quartile range compared with the full range, replacing the mass of 'outlier' points with stepped boxes. The other three draw a mark for every car, which the question rules out.

**426.** A. The slides show a violin plot with a rug plot along the bottom axis, and the notebook says rug plots are typically coupled with other distribution types to add extra information that may not be present. The ticks show the location of individual values without covering the violin.

**427.** A, B, D. Box 1 covers 50% (25th to 75th percentile), box 2 covers 75% (12.5th to 87.5th), box 3 covers 87.5% and box 4 covers 93.75%, so box 4 adds 6.25%. Each box adds 2^(-i) x 100%, which is half of what the previous box added, not the same amount.

**428.** A, B, D. The notebook says the distribution of all car prices has a thin, narrow box with many, many 'outlier' data points, and that in the boxen plot the data past the original box (the middle 50%) is represented by a series of stepped boxes, each containing half of the remaining data. A point per car is a strip or swarm plot and a mirrored density curve is a violin plot.

**429.** B, C, D. The notebook gives exponential (width proportional to the number of data points the box contains), linear (width reduced by a constant linear factor for each step) and area (width proportional to the percentage of data covered). The number of boxes is controlled by k_depth=, not by width_method=.

**430.** C. The notebook defines 'exponential' as the width of each box being proportional to the number of data points it contains. 'linear' reduces the width by a constant factor at each step, 'area' makes the width proportional to the percentage of data covered, and 'tukey' is a setting of k_depth=, not of width_method=.

**431.** A, C, D. A rug plot draws a tick per value, and strip and swarm plots draw a point per value. A boxen plot summarises the data as boxes at successive quantiles and a violin plot as a smoothed density shape, which is why the notebook overlays rug or swarm plots on violins to show the individual values.

**432.** B. In the notebook both calls receive the same ax from a single plt.subplots() call, which is what layers the points over the violins. Calling plt.subplots() again rebinds ax to a brand-new Axes in a new figure. The colour, the call order and the shared columns are all the same as in the working notebook version.

**433.** A. stripplot draws each data point with jitter, and passing the same ax with the same x= and y= columns places the points over the matching boxes. boxenplot and violinplot would add another summary shape, not the individual cars, and the rugplot option draws axis ticks with the columns swapped.


## L13 Kernel density estimation

**434.** B. A PMF assigns a probability P(X = x) to each value of a discrete variable, and those probabilities sum to 1. A PDF belongs to a continuous variable, is non-negative and integrates to 1, with probabilities given by areas under it. The roles are not interchangeable, and a density value is not limited to 1.

**435.** A, B, D. For a PMF, p(x) = P(X = x), the probabilities of all possible values sum to 1, and a value that cannot occur has probability 0. The largest probability, 1/2, belongs to 5.1. P(X ≤ 6) adds 1/4 + 1/2 + 1/8 = 7/8, and the 'single point has zero probability' rule is for continuous variables with a PDF, not for a PMF.

**436.** D. For a continuous variable, probabilities are areas: P(x1 ≤ X ≤ x2) is the integral of p between x1 and x2, and with x1 = x2 that area is 0. The height p(x) is a density, not a probability; the lecture notes that over a tiny interval of width ε the probability is roughly ε times p(x).

**437.** D. P(0 ≤ X ≤ 1) is the integral of t²/3 from 0 to 1, which is t³/9 evaluated between 0 and 1, giving 1/9. 1/3 is the density height p(1), not a probability; 7/9 is P(1 ≤ X ≤ 2) and 8/9 is P(0 ≤ X ≤ 2).

**438.** A, C, D. The lecture defines a PDF by non-negativity, a total integral of 1, and probabilities given by areas under the curve. Only the area is constrained, so the height can exceed 1 (the Beta density on the distributions slide reaches about 2). Summing to 1 over values is the PMF property of discrete variables.

**439.** A, B, C. All four curves share μ = 0, so they are centred at 0, and each is a PDF with area 1. Because the area is fixed, a smaller σ gives a taller, narrower curve (a peak of about 0.8 for σ = 0.5 against about 0.4 for σ = 1) and a larger σ gives a lower, wider one.

**440.** A. The lecture labels the two-peaked curve 'mixture of Gaussians' and marks it as bimodal, meaning it has two modes. The log-normal and Weibull examples each have a single peak, and the Beta example on the slide is U-shaped, with its highest density at the two ends of the interval from 0 to 1.

**441.** C. Binning turns the sample into a discrete set of bins, and once the heights are normalized to sum to 1 they behave like the probabilities of a discrete variable, which is a PMF. A PDF needs an area of 1 instead, and the KDE is the smoothed estimate introduced afterwards.

**442.** B, C, D. Each data point x_i contributes a Gaussian bump N(x; x_i, h²), centred on the point itself with standard deviation h, the bandwidth parameter. The estimate is the sum of the n bumps divided by n. No bins are involved, and one bandwidth h is shared by all the kernels.

**443.** B, C, E. The slide is annotated 'increasing bandwidth parameter h, increasing smoothness' from left to right, and the same sample is marked under every panel. A low bandwidth gives a spiky curve that follows individual points, an appropriate one matches the true density, and a high one blends everything into one hump.

**444.** C. A single featureless hump is the sign of too much smoothing: the kernels are so wide that the two groups blend together. Reducing the bandwidth (bw_adjust below 1, or a smaller bw_method) lets the two peaks appear. fill and clip change how the curve is shaded or truncated, not how much it is smoothed.

**445.** A, B, C. The notebook introduces histograms as a simple density estimate whose appearance depends on the bin width and the number of bins. With 6 bins the view is coarse and can miss features; with 250 bins the shape is lost to the raw data, which makes the plot noisy, not smooth.

**446.** A. With stat='density' the bars are scaled so that the area of the histogram (its integral) is 1, as for a probability density. With stat='probability' the heights, not the area, add up to 1, which the notebook says often makes sense for a histogram because it has a discrete number of bins. The KDE overlay is controlled by kde=True, not by stat.

**447.** A, B, C. kdeplot draws the KDE directly, histplot adds one when kde=True, and the notebook points out that violin plots have been using KDE all along for their outline. A plain histogram with more bins and a scatterplot involve no kernel smoothing.

**448.** B. The notebook says the KDE can be turned on or off inside sns.histplot() with kde=True or kde=False. stat='density' only rescales the bars so that their area is 1, fill= shades a kdeplot, and bins= takes a number of bins, not the name of a curve.

**449.** B. The notebook states that Seaborn uses a Gaussian kernel function and calculates the KDE with SciPy's scipy.stats.gaussian_kde(). linkage() is the hierarchical clustering function used in Lecture 16, and numpy.histogram() only bins data.

**450.** C. A number passed to bw_method sets the smoothing bandwidth to a specific value instead of using Scott's automatic rule, and 0.05 is a small one. The notebook follows this cell by noting that when the bandwidth is too small the kernels of neighbouring points do not overlap enough and individual data points become visible again.

**451.** D. bw_adjust is a multiplicative factor on the bandwidth selected by bw_method and is 1 by default. A factor of 3 widens every kernel and smooths the curve, whereas the notebook's bw_adjust=0.1 example does the opposite. To set a specific bandwidth value you pass a number to bw_method.

**452.** A, C, E. bw_method chooses how the bandwidth is determined: Scott's method by default, or a number for a specific value. bw_adjust then scales whatever bw_method produced and defaults to 1. The notebook also passes both arguments to sns.violinplot(), as in the last two lines of the snippet.

**453.** A. A violin's outline is a kernel density estimate, and the notebook notes that its bandwidth can be set with bw_method= and bw_adjust= just as in kdeplot. bw_adjust=0.5 multiplies the default bandwidth by 0.5, so the outline is less smoothed and shows more detail. It does not resize the violin or drop any data.

**454.** B. With a large bandwidth every kernel is wide, so the estimate gives non-zero density to prices below zero, which makes no sense here. clip= truncates the KDE to the range given by the tuple. It does not filter the data or change the bandwidth.

**455.** B, D. The notebook lists two truncation arguments: cut=, which works from its value together with the smoothing bandwidth, and clip=, which takes an explicit (low, high) tuple such as (0, 80000). levels= sets the number of contours in a 2D KDE, and neither argument removes rows from the DataFrame.

**456.** A. Giving kdeplot both x= and y= produces a two-dimensional kernel density estimate, drawn as density contours over the price and mileage plane. The notebook uses it right after the scatterplot of the same two variables. No regression line or binning into a heat map is involved.

**457.** A, C, D. In the notebook, fill= shades the levels of the contour plot, levels= sets how many contours are drawn, and hue= colours the data by a categorical column, here manual versus automatic transmission. The bandwidth is controlled by bw_method and bw_adjust, not by levels.

**458.** B, C, E. The notebook reads two peaks off the contours, both near 10,000 miles but near prices of about 10,000 and 22,000, and says these features were not obvious from the scatterplot. Colouring by transmission then shows that one region is driven mainly by manual cars and the other by automatic cars.

**459.** C. Seaborn takes column names as strings, so hue must be 'transmission' in quotes; the bare word transmission is a Python variable that does not exist and raises a NameError. The other three lines are taken from the notebook and run as written.

**460.** D. The notebook combines two boolean Series with &, each in parentheses, and uses .isin() to test membership in a list. Python's 'and' and 'in' do not work element by element on a Series, | would also keep non-Toyota cars with those transmissions, and == against a two-item list is not a membership test.

**461.** C. .unique() returns the distinct values found in a column, which the notebook uses to see which transmission types exist before keeping only 'Manual' and 'Automatic'. Counts per value would come from value_counts(), and unique() neither filters rows nor returns a single True or False.

**462.** B, D, E. A contour line joins the points at which the function has one constant value; the slide annotates one curve with f(x, y) = 0.1. On the topographic map the lines crowd together where the ground rises quickly, and the two-peaked surface appears as two nests of closed curves. Lines for different values cannot cross, since a point has only one value.

**463.** D. The slide is titled 'gradient descent' and labels the start of the orange path 'initialization' and its end 'minima'. Each segment is one step that moves towards lower contour values, zig-zagging across the valley until it reaches the lowest region. The contours themselves show the value of the function.

**464.** B. In N(x; μ, Σ), μ is the vector of means and Σ is the covariance matrix. The bell-shaped surface on the slide peaks at the mean, (0.5, 0.5), and the diagonal Σ with equal entries of 0.2 gives the same spread in both directions with no covariance between x1 and x2.

**465.** A, B, E. The notebook says that with too small a bandwidth the kernel of one data point does not overlap enough with its neighbours, so individual points show through, and with too large a bandwidth the shape is lost because everything is blended. Its large-bandwidth example gives non-zero probability to negative prices. Oversmoothing removes peaks; it does not create them.


## L14 Colour

**466.** A, C, D. The introduction slide draws three arrows from 'colours': they help organize your display (for example separating clusters), provide meaning to your data (treatment versus control) and imply significance (strong positive or negative cells). Colour does not replace labels, and accessibility has to be designed for separately.

**467.** A. The lecture groups colour models as additive (RGB), subtractive (CMY/CMYK) and intuitive or perceptual (such as HSL). Sequential, diverging and qualitative are types of colour scheme for data, and nominal, ordinal and quantitative are types of data.

**468.** A, C, D. On the additive slide, red and green give yellow, green and blue give cyan, and red and blue give magenta. Adding all three primaries gives white, not black; black is the absence of colour.

**469.** A, B, D. In the additive model every colour is a combination of R, G and B values: (0, 0, 0) is black, (255, 255, 255) is white, and the lecture shows it as the model of digital displays. Printing with ink uses the subtractive CMYK model, and hue angles with lightness percentages belong to HSL.

**470.** C. Each pair of hex digits is one channel, and 88 in hex is 8 × 16 + 8 = 136, so the colour is (136, 0, 136), the purple on the slide. (88, 0, 88) reads the hex digits as if they were decimal, (128, 0, 128) would be #800080, and (0, 136, 0) puts the value in the green channel.

**471.** A, C, D. A hex code has one pair of hex digits per channel, each running from 00 (0) to FF (15 × 16 + 15 = 255), which is 256 values. The hex digits A to F stand for 10 to 15, so A is 10. #FFFF00 has red and green at full strength and no blue, which is yellow.

**472.** B. The code reads as R = 00, G = FF, B = 00, so only the green channel is on, at its maximum of 255. Pure red would be '#FF0000', pure blue '#0000FF', and yellow is red plus green, '#FFFF00'.

**473.** A, B, E. A mixture shows the light that neither ink absorbs. Cyan and yellow absorb red and blue, leaving green; magenta and yellow absorb green and blue, leaving red; cyan and magenta absorb red and green, leaving blue.

**474.** C, D, E, F. The lecture presents CMYK as the printing model: no ink leaves white, and adding inks removes more light until C + M + Y gives black, with a separate K ink added for deeper blacks and detail. Magenta absorbs green; it is yellow that absorbs blue.

**475.** D. Saturation is the 'colourfulness' of the hue, and at 0% there is no colour left, so the swatch is grey whatever the hue; the slide shows this for H = 240° with S = 0%. Pure blue needs S = 100%, while white and black come from lightness at 100% and 0%.

**476.** A, B, E, F. In HSL, hue is the angle around the wheel (0° red, 60° yellow, 120° green, 180° cyan, 240° blue, 300° magenta, back to red at 360°), saturation is how colourful the hue is, and lightness goes from black to white. White comes from lightness at 100%, not from saturation, and only hue is an angle.

**477.** A, C, E. The lecture shows HSL and then 'other perceptual models': HSV, HSB (brightness) and HCL (chroma and luminance), all built around a hue angle plus two further dimensions. RGB is the additive model and CMYK is the subtractive model.

**478.** A. The lecture says that varying the lightness of a single hue is typically the approach for a quantitative scale, so that a reader can tell whether one colour stands for a larger or smaller value than another. Using hue for magnitude is the 'rainbow' mistake the lecture warns about, and distinct hues are for categories.

**479.** A. The lecture states that to maximize the efficiency of judging absolute values, the colours are often divided into discrete classes or intervals, for example 0-20, 20-40 and so on. A reader can match a cell to one of a few legend steps more easily than to a point on a continuous ramp. The variable stays quantitative.

**480.** D. A diverging scale varies the lightness of two hues to show values changing in two directions on either side of a specific value, which is often zero but can be an average or another meaningful value. A single-hue converging scale would hide which side of the average a region is on.

**481.** A, C, E. The lecture describes diverging scales as two hues whose lightness varies on either side of a specific value, often positive and negative around zero but possibly centred on an average. It shows both a continuous and a discrete version, and a non-symmetric example with one class on one side and six on the other.

**482.** C. The lecture marks the split between 'None' and the red classes and labels the legend a non-symmetric diverging scale: two hues diverge from a meaningful point (no cases), but one side has a single class and the other has six. It is not single-hue, since blue and red are both used.

**483.** B. Both legends start pale at 50% and darken towards 100%, so the palest colours of the two hues meet where the groups are evenly split. The lecture circles that pale end of both ramps as the 'zero point' the two hues diverge from. A midpoint does not have to be the number zero.

**484.** D. When the range of the colour scale is taken from the observed data, a single extreme value pulls the top of the scale up (to 99 here), so the other cells are squeezed into the pale end and their differences disappear. The lecture's note reads that an outlier may stretch the colour scale beyond meaning.

**485.** C. The lecture contrasts using the observed data to determine the range of the colour scale (42 to 83, strong contrast) with setting it to the full range of the observable data (0 to 100). In the second version the data occupy only part of the ramp, so every cell is a similar light blue.

**486.** B, C, E, F. The lecture calls it a common mistake that can cause misinterpretation. It adds that it is not inherently wrong, because the data may be faithfully represented, but misleading visuals are poor design, and that assumed colour associations can attach meaning where none is present. Its advice is to avoid a rainbow colour scale.

**487.** B. viridis is one of the perceptually uniform sequential colour maps the lecture shows from the Matplotlib documentation (viridis, plasma, inferno, magma, cividis). jet and hsv are rainbow-style maps that encode magnitude with hue, which the lecture says to avoid, and tab10 is a qualitative set of distinct hues for categories.

**488.** A. The lecture circles the 'hot hues' at the top of the legend and the 'cold hues' at the bottom and notes that the cold hues can be confused as hot hues: magenta and purple look close to the pinks and reds used for high temperatures. This is a consequence of using many hues for a quantitative variable.

**489.** A. The green and yellow classes are neighbours (0.7-0.79 and 0.8-0.89), so the data change only slightly across that line, but the jump in hue makes it look like a strong gradient. The lecture marks the multi-hue map as wrong and the grey map as right for this reason.

**490.** A, C, E. The lecture says variation in hue is typically the approach for categories, that lightness should be avoided because it becomes hard to distinguish categories, and that texture or patterns can serve as an additional visual aid. Converging and diverging scales imply an order or a midpoint that nominal categories do not have.

**491.** D. The lecture puts the maximum number of hues at approximately 10 to 12 and illustrates it with twelve numbered swatches. Beyond that, categories become hard to tell apart and other strategies are needed.

**492.** B, D, E. For a high number of categories the lecture suggests interactivity, revisiting the data to filter or group differently, or adding texture and patterns as an extra visual aid. Lightness steps make categories hard to distinguish, and a continuous rainbow gives neighbouring categories nearly identical colours.

**493.** C. The pay components are nominal categories, so the lecture labels the blue-grey version a 'single hue converging scale' and marks it wrong, and marks 'different hues for different categories' as right. Shades of one hue are hard to match to the legend and suggest an order that is not there. Five hues is well under the 10 to 12 limit.

**494.** B. The answers are ordered and have a natural midpoint, Neutral, with disagreement on one side and agreement on the other. The lecture shows exactly this example with a diverging scale: blues for disagree, a pale centre for neutral and reds for agree. Unrelated hues would throw away the order.

**495.** A, C, D. The lecture defines ordinal data as categorical data that can be ordered and says that, because of the ordering, colour choice can function much like it does for quantitative data, using a converging (sequential) or diverging scale. The 'avoid lightness' rule is for nominal categories with no order.

**496.** B, C, E, F. The lecture says colour can bring focus to important categories: one category in a brighter or bolder shade stands out, and grey, the unsaturated form of a hue, is powerful for de-emphasizing the rest. Making everything equally bold removes the contrast that creates focus.

**497.** D. Only one bar has a saturated colour, so the eye goes straight to 'All women', while the grey bars recede into context. This is the lecture's use of colour to bring focus to an important category. The bar lengths, not the colours, carry the quantities.

**498.** B, C, D, F. The slide lists alternative hues for green and for red, and then non-colour cues: symbols (a cross for bad, a tick for good), textures, marker shapes and line styles, so that the message does not depend on telling red from green. Making red and green more saturated does not help someone who cannot separate them.

**499.** C. ColorBrewer offers sequential, diverging and qualitative schemes, matching the lecture's cases: ordered values (the lecture's 'converging' scales), values on either side of a midpoint, and unordered categories. Additive, subtractive and perceptual are types of colour model, not of colour scheme.

**500.** B, C, D. The group shown on the slide is viridis, plasma, inferno, magma and cividis. jet and hsv are rainbow-style colour maps that run through many hues, the kind of scale the lecture advises against for quantitative data.

**501.** B. vmin and vmax fix the ends of the colour scale. Setting them to 0 and 100 is the lecture's 'full range of the observable data' case: the data use only part of the ramp, so differences are washed out compared with a scale that runs from 42 to 83. The single-hue 'Blues' map stays sequential.

**502.** A. Values on either side of zero call for a diverging scale: two hues whose lightness varies away from a central value. 'RdBu' runs from red through a pale centre to blue. 'Blues' and 'viridis' are sequential maps for values that only go one way, and 'tab10' is a qualitative set of hues for categories.

**503.** D. Unordered categories should be distinguished by hue, and 'colorblind' is one of Seaborn's named qualitative palettes shown in the lecture (deep, muted, pastel, bright, dark, colorblind). 'Blues' and 'viridis' vary lightness in an ordered way, which the lecture says to avoid for categories, and 'RdBu' implies two sides of a midpoint.


## L15 Annotations

**504.** A, D, E, F. The annotated example labels the title, axes labels, legend, callouts, guidelines or gridlines, user guide, captions, footnotes and fonts. Kernel bandwidth belongs to KDE and dendrogram linkage to cluster maps; neither is an annotation device.

**505.** A. A statement title states the finding the reader should take away. The descriptive version on the slide is 'Monthly Sales from January to June', the question version is 'Why Did Sales Drop After April?' and the artistic version is 'The April High'.

**506.** B, C, D. A descriptive title says what the chart shows, a question title poses the question the chart answers, and an artistic title is evocative without being literal. 'Sales Peaked in April, Then Declined' asserts a finding, which makes it a statement title, and 'The April High' asserts nothing specific.

**507.** A, C, D, F. The lecture labels the Financial Times cricket title as a statement, the Bloomberg climate title as a question, the Hamilton title as descriptive and National Geographic's 'Migration Waves' as artistic. 'Migration Waves' makes no claim, so it is not a statement, and the climate title asks, it does not describe.

**508.** B. A statement title, such as 'Sales Peaked in April, Then Declined', delivers the conclusion in the title. A descriptive title only says what is plotted, a question title leaves the answer to the reader, and an artistic title may not convey the finding at all.

**509.** C. The lecture puts question marks beside both unlabelled axes: without axis labels the reader cannot tell what the numbers are or what units they are in. The corrected version adds 'Sales (in 000s)' and 'Month'. A single series needs no legend, and gridlines are optional.

**510.** A. set_xlabel and set_ylabel add the axis labels, and set_title adds the title. The title asserts a finding ('prices rise with brand prestige'), which makes it a statement title in the lecture's terms; a descriptive title would only say what is shown, such as 'Used Car Prices'.

**511.** D. The lecture notes that scientific notation is hard to parse and marks the version with 300K, 600K, 900K, 1.2M and so on as easier to interpret. The reader no longer has to notice the 1e6 multiplier and do the multiplication.

**512.** A, B, C. The lecture marks the '1e6' axis as hard to parse and the K and M labels as easier to interpret, and it labels the dense axis 'crowding of tick marks', with fewer ticks as the fix. More ticks add clutter, and an axis label names the variable but does not replace the tick values.

**513.** B, C, D, F. The legends slide shows four approaches: traditional, in title, in-place and legend as another chart. Footnotes hold metadata such as sources and credits, and gridlines help read values; neither is used to identify series.

**514.** C. The lecture calls this an 'in title' legend: the coloured words in the title identify the series. A traditional legend sits in its own box, an in-place legend puts labels next to the lines, and 'legend as another chart' uses a second small chart in matching colours.

**515.** B. The lecture circles the label beside the Alastair Cook line and marks it 'in-place': the labels sit next to the data they identify, so the reader does not have to look back and forth to a separate box. A user guide would explain how to read the chart, not name the lines.

**516.** A, B, D. The chart guidelines slide shows tick marks, y-axis gridlines, x-axis and y-axis gridlines together, and a reference line. Captions and footnotes are text annotations covered separately in the lecture.

**517.** B. axhline draws a single horizontal line across the axes at the given y value, which matches the lecture's 'reference line' panel with its red dashed line at 60. Gridlines at every tick would come from ax.grid(), and a callout needs text.

**518.** A, C, F. ax.grid(axis='y') draws a line at each y tick (y-axis gridlines), ax.axhline(60) draws one horizontal reference line, and set_xlabel and set_ylabel add the axis labels. Nothing here creates a legend (ax.legend), a callout (ax.annotate) or a title (ax.set_title).

**519.** D. The lecture labels it a reference line. It marks where a video would sit with exactly one like per 240 views, so points above it have more likes per view than that ratio. It is not fitted to the data, which is why most points lie on one side of it.

**520.** C. User guides are instructions on how to read the plot or use interactivity features, if present. Sources and credits belong in footnotes, a sentence with the takeaway is a caption or statement title, and a label attached to a point is a callout.

**521.** B, D, E. The lecture says a user guide may be a paragraph or a few short words, that how much instruction to give depends on the audience, and it shows one listing hover, drag, scroll and reset. Its first example, a 'How to Read' box, is for a static chart, and sources and dates go in footnotes.

**522.** A. The block tells the reader how the visual encodings work, which is what the lecture means by a user guide. A footnote would carry sources and credits, a callout would point at a particular data point, and a title would name or summarize the graphic.

**523.** A, B, E. The captions slide shows bottom, side and top captions and an explanatory caption that puts 'overall upward trend' in bold, and the lecture notes that captions in scientific papers can be quite explanatory. Copyright and confidentiality notes are usage information, which belongs in footnotes.

**524.** D. A callout is text attached to a specific data point or region, usually with a line or arrow, to explain it; the lecture marks the similar 'United States' and 'China' notes on this chart as callouts. The chart's legend is the row of coloured continent names, and a footnote would sit below the chart.

**525.** B. In ax.annotate, xy is the point being annotated and xytext is where the text is placed; arrowprops draws an arrow from the text to xy. The result is a callout like the 'Peak: 85' box in the lecture's annotated example, pointing at the April value.

**526.** B, C, D, F. The lecture describes footnotes as a convenient place for useful information (metadata): data sources, credits, attribution to recognize others' work or ideas, usage information and time or date stamps. Interaction instructions belong in a user guide, and the main message belongs in a title or caption.

**527.** A. Attribution recognizes others' work or ideas, which is what 'Inspired by Tufte (2001)' does in the lecture's example footnote. The source line names the data ('Company sales data (2025)'), credit names the people who made the chart ('DIAG Visualization Team'), and usage gives copyright or confidentiality terms.

**528.** B, D, E. Footnotes carry metadata such as the data source, user guides explain how to read the plot or use its interactivity, and callouts attach a note to a particular point. 'Sales (in 000s)' beside the axis is an axis label, and the sentence above the plot is a statement title.

**529.** A, B, E, F. The lecture says font choice can affect legibility and coordination with the visualization, that bold, italic or larger fonts add emphasis, that changing fonts too often adds visual complexity, and that emphasis is lost if everything is emphasized. Using many font families or styling every label works against all four points.

**530.** C. With the title and the tick labels all styled for emphasis, nothing stands out and the mixed styles add visual complexity. The lecture's arrow links this chart to the point that emphasis is lost if everything is emphasized; the version marked right uses one plain, consistent style.

**531.** B. Bold is used once, on the label the annotation discusses, so the reader's eye is led to that row. This is the lecture's point that bold, italic or larger fonts add emphasis, and that it works because the other labels are not emphasized. Income is shown by the shading of the bars, not by the font.

**532.** A, D, E. The audience block lists three things: familiarity with the chart type, knowledge of the subject matter and the ability to interpret the meaning of the data. These determine how much explanation, such as a user guide or captions, the readers need.

**533.** A, B, D, F. The lecture's advice is organised under audience, tone, focus and purpose. A 'reading' tone calls for more annotations so that values can be read precisely, focus asks which items to emphasize, explanatory charts get more annotations to deliver the message, and exploratory charts get user guides and light annotations that support exploration.

**534.** C. Under 'Tone', the lecture says that for reading you use more annotations for precise value reading, and value labels on every point do exactly that. Focus would single out particular items, and an exploratory purpose calls for light annotation.

**535.** D. A statement title plus callouts and highlighting steer the reader to one message, which is the lecture's explanatory purpose: more annotations to achieve the intended message. An exploratory chart would instead carry a user guide and light annotations such as guidelines.

**536.** A. The sentence summarizing the chart is labelled a caption, and the box attached by an arrow to one data point is labelled a callout. Footnotes on the same example are the lines giving the units and the source, and the user guide is the separate 'How to Read' box.

**537.** D. label= names each line and ax.legend() collects those names into a legend box, which is the lecture's 'traditional' legend. An in-place legend would need text placed next to each line, and a legend in the title would need the names written into the title in matching colours.

**538.** B. ax.text writes 'Product A' just to the right of the last point of the line, in the line's own colour, so the label sits next to the data it identifies. That is the lecture's in-place legend. A traditional legend would be a separate box, and a user guide explains how to read the chart.

**539.** A. The small text sits at the bottom-left of the figure and names where the data came from, which is the lecture's footnote, a convenient place for metadata such as data sources, credits, attribution, usage information and date stamps. A callout would be attached to a data point inside the plot.


## L16 Heat and cluster maps

**540.** A, B, C. The lecture defines heat maps as two categorical axes forming a tabular layout of value pairs, with each cell coloured to indicate its value, and says they are mainly for an overall sense of patterns or order of magnitude, less so for reading specific values. Two quantitative axes describe a scatterplot.

**541.** C. The lecture says heat maps are mainly to provide an overall sense of patterns or the order of magnitude, and less so for reading specific values. Colour is judged only roughly, so exact values are better read from a table or a bar chart.

**542.** B, C, D. The lecture says the pattern is strongly affected by the choice of colour palette and by the sorting of values along each axis. Nominal categories have no inherent order, which gives you freedom to arrange them, in contrast to ordinal data, whose order carries meaning. The advice is to experiment while staying faithful to the data.

**543.** A. Brands are nominal, so the lecture says you have flexibility in their ordering; the notebook switches them from alphabetical to ranked order. Years are ordered, and shuffling them by hand would break the reading of a trend over time.

**544.** C. The pair is labelled 'unsorted' and 'sorted': the values are identical, but sorting along the axes puts similar values next to each other so that a pattern appears. This illustrates that the pattern is strongly affected by the sorting of values along each axis. The palette comparison is a separate pair on the same slide.

**545.** B, D, E. The darkest cells mark the highest values, here late September, and the blank cells fall where a month has no such day. This is the use the lecture gives for heat maps: an overall sense of patterns, less so reading specific values, so a precise count cannot be recovered from a shade.

**546.** B. The lecture shows this chart as a heat map example: two categorical axes form a table, and each cell's value is encoded by colour, with circle size added as a second cue. It is not a scatterplot, because the positions are categories, not quantitative values.

**547.** D. The lecture says heat maps mainly give an overall sense of patterns or order of magnitude and are less suited to reading specific values. Printing the number in each cell gives back the exact values, while the colour still carries the overall pattern.

**548.** A. In a clustermap or clustergram, a dendrogram is present along one or both axes of the heat map. The dendrogram shows the hierarchical clustering of the items, and the items are arranged to follow it. A colour bar and printed values can appear on any heat map.

**549.** A, B, C. The lecture says the dendrograms show the hierarchical connections between items, that the clustering reinforces the pattern information in the heat map, and that the combination allows deeper analysis. The items are re-arranged to follow the clustering, and the data must be in the same matrix shape as for a heat map.

**550.** D. Two hues, green and red, get brighter in opposite directions from a meaningful midpoint, the 1:1 ratio shown in black, which makes it a diverging scale. The tree is a dendrogram: hierarchical clustering has grouped rows with similar expression patterns, which is why blocks of similar colour appear together.

**551.** C. Both comparisons are inclusive (>= and <=), so the years 2009, 2010 and so on up to 2019 are all kept, which is 11 years. The notebook describes this as the most recent 11 years of the data set. Counting 2019 - 2009 = 10 forgets that both end years are included.

**552.** B. Grouping by both brand and year and taking the mean gives one average price for every brand and year combination, and reset_index() turns brand and year back into ordinary columns. The result is still a long table; the matrix with one row per brand and a column per year only appears after pivot().

**553.** D. After groupby(['brand', 'year']).mean(), brand and year form the index of the result. reset_index() turns them back into ordinary columns, so that pivot() can refer to them by name with index='brand' and columns='year'. The reshaping into a matrix is done by pivot(), not by reset_index().

**554.** C. index= names the column whose values become the rows, columns= the one whose values become the column headers, and values= the one that fills the cells. Brands as rows, years as columns and price in the cells is the notebook's call. Swapping index and columns would put years down the side.

**555.** A, B, D. pivot(index='brand', columns='year', values='price') turns the long table of averages into a matrix: brands as the index, one column per year, and the mean price in each cell. This is the tabular shape that matches the heat map. The three-column table with one row per brand and year is what exists before the pivot.

**556.** A, B, D. The notebook stresses that Seaborn's heat map and cluster map functions do not follow the usual x=, y= and data= syntax: the table must already match the heat map's layout and is passed to data=. It also notes that they do not use palette=; colours are set with a colour map through cmap=.

**557.** B. The notebook points out that heatmaps and clustermaps do not use the palette= parameter; they use colour maps, set with cmap=, as in cmap='mako'. Line 1 is the notebook's own call, an empty string is how the notebook removes an axis label, and set_title() is used there too.

**558.** A. The notebook explains that a palette contains a set of colours, a list of specific colours, so it is discrete, whereas colour maps are continuous changes in colour. A heat map colours cells by a quantitative value, so it needs a colour map, and Seaborn uses the cmap= parameter for that.

**559.** D. Setting the x and y labels to an empty string removes the axis labels (the names 'year' and 'brand' taken from the table), and set_title() adds a title. The tick labels, that is the individual years and brand names, and the colour bar are left as they are.

**560.** B, C, E. sort_values(by=2019, ascending=False) sorts the rows by the column labelled 2019, largest first, so the brands move from alphabetical to ranked order. No columns are moved or removed. The notebook does this to show that re-ordering the items changes the pattern that is displayed.

**561.** B. With the rows ranked by price, the dark and light cells line up, and the notebook notes that we clearly see the trend that the higher-end car brands sell for higher values. The data are unchanged; only the ordering of a nominal axis made the pattern easier to see.

**562.** A, B, E. The notebook says clustermap() adds hierarchical clustering to the heat map and that the items along both axes are clustered, with dendrograms showing the connections. The rows and columns therefore follow the clustering order. The input is the same matrix-shaped table, and the cell colours still show the average price.

**563.** C. The notebook reads from the dendrogram that Mercedes, Audi and BMW form one cluster and the other car brands form a second, and remarks that the clustering has grouped the high-end cars together. The clustering is based on the price values, not on the names.

**564.** A, B, D. linkage comes from scipy.cluster.hierarchy and, in the notebook's words, is a clustering algorithm that creates clusters based on their quantitative values; dendrogram() then draws the tree from its result Z. The index of df_hm holds the brands, so they become the leaf labels, and the orientation argument turns the tree on its side. No heat map is drawn here.

**565.** A. The notebook says the dendrogram is created using SciPy's hierarchical dendrogram function and shows that it can be made on its own with linkage and dendrogram from scipy.cluster.hierarchy. pivot() only reshapes the table, and the other two functions have nothing to do with clustering.

**566.** C. After the groupby, df_hm is still a long table with the columns brand, year and price. The notebook's summary is that heat maps and cluster maps require the data to be in the same shape as the visualization, so the averages must first be pivoted with index='brand', columns='year', values='price'. Sorting is optional.

**567.** A, D, E. The notebook computes the averages with groupby and mean, re-arranges them with pivot() into a matrix that matches the heat map, and summarises that heat maps and cluster maps require the data to be in the same shape as the visualization. These functions do not use the x=, y= syntax, and their colours are set with cmap=.


## L17 Infographics

**568.** A. The lecture defines an infographic as a combination of multiple visualizations within a single composition that tells a story on a single topic or a group of related topics. A decorated single chart is not a composition of several visualizations, and a dashboard of unrelated charts does not tell one story.

**569.** A, C. The lecture gives two conditions: the medium permits the space to tell a more complete story, and the viewer has the time to digest it. A quick glance, a cramped column or a single number are the opposite of those conditions.

**570.** A. The lecture states that infographics most often take the form of a poster. Dashboards and slide decks are other media, and a data table is not a composition of visualizations.

**571.** A, C, D. The lecture lists three typical elements: a title, explanatory sentences or paragraphs, and additional information such as authors, sources or resources. Filtering widgets and raw data tables are not on the list.

**572.** B. The lecture says that in a digital format an infographic may incorporate interactive elements. It does not say that interactivity is required, forbidden, or a replacement for text.

**573.** C. The lecture labels the frame as the overall structure and boundaries. The perspective or main message is the angle, and the key element to emphasize is the focus.

**574.** C. Focus is the key element to emphasize, and the lecture says to use focus to guide the viewer. The other four cities are still drawn, so nothing has been removed from the frame, and the colour carries meaning, so it is not fluff.

**575.** C. In the lecture's diagram the banner is labelled 'Angle', defined as the perspective or main message. The frame is the outline of the whole composition, and the focus is the highlighted bar chart inside it.

**576.** A, C, D. The lecture allows infographics to be artistic and creative, but says the rules of good data visualization still apply and that visual fluff harming data integrity or interpretation should be avoided. Nothing in the lecture relaxes accuracy or encourages decoration for its own sake.

**577.** A, B. The ribbon, stars and crown are visual fluff that make the bars harder to read, and the result is no longer a clear, accessible visualization. The lecture sets no minimum number of chart types and has no rule against bar charts; its 'Creative and Effective' example is itself a bar chart.

**578.** A, C, E. The lecture says the arrangement of pieces is important: keep it easy to navigate and make the components fit together and complement each other, as in its 'A Complete Story' example. It does not ask for a single chart type or exclude maps.

**579.** D. The bracket under the three charts is labelled 'A Complete Story': each component contributes a different aspect and they complement each other. The example is about components working together, and it states no rule about chart order or how often a chart type may appear.

**580.** C. The numbered badges give the viewer a reading order from the study overview to the takeaway, which is what makes the composition easy to navigate. The example still has a title, has only one chart, and the numbers say nothing about data reliability.

**581.** B. The story is read from the bottom of the poster upwards, so without the numbers and the trail a viewer would start at the top with the conclusion. This is the lecture's 'keep it easy to navigate' advice applied to a creative layout. The lecture has no rule tying numbers to background colour or chart count.

**582.** D. The dashed lines link each piece to the next and show how the views relate (country, city, neighbourhood, building), which makes the components fit together and the poster easy to navigate. The other options are not infographic best practices from this lecture.

**583.** A, C, D. The lecture says to consider angle, frame and focus, decide what should be in focus, use focus to guide the viewer and use the frame to its strongest advantage. Equal emphasis everywhere is the opposite of focus, and the angle is the perspective or main message, not a rotation.

**584.** B. Sentences that explain key points or provide auxiliary context are one of the typical elements, and here they tie three different charts to one topic. The questions are rhetorical headings on a static poster, so nothing is submitted or filtered.

**585.** A, B, C. The poster has all three typical elements from the lecture: a title, explanatory text (the paragraph on how to read the numbers and the notes), and source and author information in the footer. It is a static image without widgets, and its sections are not numbered.

**586.** A. The lecture says to use an infographic when the medium permits the space and the viewer has the time to digest the story; five seconds on a slide gives neither. Infographics are not limited to print, since the lecture notes that digital ones may include interactive elements.

**587.** A, B, D. Three different visualizations and a text panel are combined into one composition whose arrows all point to a single message, which matches the lecture's definition and typical elements. The figure is static, so nothing is filtered, and the three charts are of different types.

**588.** A, B, D. The lecture says the arrangement of pieces is important, the infographic should be easy to navigate, components should fit together and complement each other, and there is room to be creative in how you use your visualizations. Charts meant to be read in isolation are the 'disconnected pieces' it warns against.


## L18 Interactivity

**589.** A. The lecture contrasts the past, when only print media was available, with today, when technology enables interactive visualizations. The other options are not claims made in the lecture.

**590.** A, B, C. The introduction shows interactivity changing the angle, frame and focus, facilitating manipulation (for example dropdowns for the x-axis, y-axis and grouping) and enabling dynamic displays. It never claims that interactivity guarantees one interpretation or replaces good chart choice.

**591.** C. The lecture's 'Frame' illustration is exactly this: a range slider turning the full dataset (2000 to 2025) into a selected view (2015 to 2020). The chart type is unchanged, and no part of the remaining data is emphasized over another.

**592.** D. The lecture's 'Facilitate manipulation' illustration shows X-Axis, Y-Axis and Group By dropdowns next to a scatter plot. Dynamic displays in the lecture are animation, transitions, real-time updates and hover interaction, and no data is contributed by the user here.

**593.** A, B, D. The dynamic displays panel lists animation (show change over time), transitions (smooth updates), real-time updates (see new data as it arrives) and interaction (hover for details). Print export and fixed labels are static, not dynamic.

**594.** A, C, D, F. The lecture says not everything should be interactive, features must be fundamentally justifiable, careless use may obstruct understanding, and judging the benefit is part of the design process. It also says digital does not automatically imply interactive, so there is no rule that screens need interactive features or that more is better.

**595.** A. Under 'Discovery' the lecture says interactivity can allow your user to discover insights themselves, and under 'Effort' that it also requires effort by the user to be rewarding. Both points are about the user, not the designer.

**596.** A, B, D. The lecture says that if you have a story to impart it is your responsibility to make it clear, that you should not put unnecessary effort onto users, and that interactivity should be used with purpose and not just because you can. Hiding the finding behind three controls does the opposite.

**597.** A, B, D, E. The overview shows button, dropdown, slider, selection, pan, checkbox, radio button, input box, mouse hover and scrollbar. A colour bar and axis tick labels are ordinary chart parts, not interactive elements in that list.

**598.** B. The lecture's radio button illustration uses 'By Year' and 'By Quarter', where one option is always selected. Its checkbox illustration (Region A, B, C) allows several items to be on at once, and an input box takes typed values.

**599.** A. Filtering is the experience in which users include or exclude data from the display, which the lecture also calls framing. Highlighting keeps all data and adds emphasis, annotating offers more details, and navigating gives access to multiple views.

**600.** A, C, D, F. The six experiences are filtering, highlighting, participating, annotating, animating and navigating. Aggregating and exporting are things you may do with data or figures, but they are not among the lecture's interactive experiences.

**601.** B. The lecture says filtering changes the framing on what data is presented, while highlighting creates focus by adding visual emphasis. Swapping the two is the common mistake.

**602.** A, C, D. The lecture lists toggle selection and dropdown selection of categorical items, and sliders that set a range of values for a quantitative filter. Play and pause buttons belong to animating, and mouse-over popups belong to annotating.

**603.** B. The lecture uses this chart as a filtering example: the checkboxes toggle which categories are included in the display. Highlighting would keep the male dots and add emphasis elsewhere, and participating means contributing data, not making a selection.

**604.** B. Highlighting adds visual emphasis on selected data items while the rest stay visible, which is what happens here. Filtering would remove the other laureates from the display altogether.

**605.** A, C, D. The lecture says highlighting adds visual emphasis on selected items, creates focus (dialing up the volume) and can highlight links across multiple panels. Removing data is filtering, and contributing data is participating.

**606.** A. The lecture shows this chart as a highlighting example, and input boxes to select values or items are one of its common elements for highlighting. The grey lines stay on screen, so the typed names are emphasized, not filtered.

**607.** D. Participatory visualizations let viewers take a contributory role in the data that is shown; here each reader's drawn line becomes part of the display. The map is not panned or zoomed, and the feedback is a result of the contribution, not an on-demand annotation of existing data.

**608.** A, C, E. Play/pause buttons are listed for animating, zooming for navigating, and submitting data through buttons, toggles or input boxes for participating. Panning belongs to navigating, and stop, reset or speed buttons belong to animating.

**609.** C. Annotative experiences give users on-demand, temporary displays of information, such as a popup on mouse-over. The other descriptions are filtering, participating and animating.

**610.** A, C, D. The lecture lists mouse-over popup dialogs, selecting items to reveal annotations in a separate panel, and buttons or toggles that turn annotations on or off. Time sliders belong to animating and panning or scrolling to navigating.

**611.** D. The lecture uses this chart for annotating: selecting a data item reveals an annotation in a separate panel, a temporary on-demand display. The other dots remain visible, and the user adds no data.

**612.** A, B, D. The lecture says animated experiences use temporal data to present the transition of data over time, notes that many animations are not interactive, and lists sliders that adjust the position in time among the common elements. On-demand displays describe annotating, and contributing data describes participating.

**613.** B. In the lecture, sliders in an animating experience adjust the position in time, here the year being displayed. Speed is controlled by a separate speed button in the lecture's list, and the slider does not filter by weight or zoom the axes.

**614.** A. The lecture says navigation experiences overcome the limitations of space by allowing users to access multiple views or explore greater levels of detail. Playing through time is animating, and emphasizing chosen items is highlighting.

**615.** A, C, D. The lecture lists panning or scrolling, zooming in and out, and moving through a sequence of panels or pages. Typing a name to colour a line is highlighting, and adding a data point is participating.

**616.** A. The lecture presents this piece under navigating: the user steps through a sequence of views that would not fit in one static image. No data is filtered out or contributed, and the main change is the view itself, not a temporary popup.

**617.** A. The lecture states that digital does not automatically imply interactive: a chart on a screen can still be static if interaction adds nothing. This fits its wider point that interactive features must be justifiable.

**618.** A, B, C. The lecture notes that some types are inherently more complex, gives chord and Sankey diagrams with crossing lines as examples, and says filtering and/or highlighting may be sensible there to provide clarity. It gives no ban for simple charts and does not suggest animation as the fix.

**619.** A, B, D. The lecture warns against feature creep, against being distracted by cool or fancy features, and says to use interactivity only when it enhances the visualization. On viewers expecting such features it says the opposite: digital does not automatically imply interactive.

**620.** A, B, D, F. The closing slide lists four considerations: medium, visualization type, avoiding feature creep, and not getting distracted by cool or fancy features. Budget and audience size are not discussed there.


## L19 Plotly Express

**621.** D. The lecture describes Plotly as a data visualization library built on JavaScript, which is why its figures can be exported for the web. Matplotlib and Seaborn are the separate ecosystem used earlier in the course.

**622.** B. The lecture calls Plotly comprehensive like Matplotlib and says Plotly Express is the Seaborn of Plotly: a high-level API with one-line plot creation. Reversing the two is the usual slip.

**623.** A, B, D, E. The lecture's list is: close integration with pandas and GeoPandas, sensible over-ridable defaults, uniform colour handling, automatic hover labels, interactive animations, export to JavaScript/HTML and a high-level API. Plotly does not render through Matplotlib, and its figures are interactive without Dash.

**624.** D. The lecture describes Plotly Express as a high-level API (one line of code) for creating nearly all the standard visualization types. Fine-grained control is what the lower-level Plotly library offers, and the other two options are not claims from the lecture.

**625.** D. The notebook loads Plotly Express with 'import plotly.express as px' and notes that px is the usual name. The name plt is the convention for matplotlib.pyplot, and plotly has no pyplot module.

**626.** B. The lecture says x=, y=, data_frame= and color= in Plotly Express are equivalent to Seaborn's x, y, data and hue, and scatter plots are made with px.scatter(). The other options keep Seaborn's argument or function names, or misspell the Plotly ones.

**627.** C. The lecture lists line_polar() for radar plots, describing a radar plot as like a circular line plot. bar_polar() makes circular bar plots, sunburst() makes hierarchical pie charts, and the lecture lists no function called radar().

**628.** A, C, D, F. The lecture's list includes imshow() for heat maps, bar_polar() for polar or circular bar plots, density_contour() for contour plots and choropleth() for choropleth maps. Heat maps in the lecture use imshow() or density_heatmap(), and treemaps use treemap(); heatmap() and hierarchy() are not in the list.

**629.** C. The notebook says colour or symbols can be used to differentiate between channels and that this adds a legend. No subplots, permanent labels or dropdowns are created by these arguments.

**630.** A, B, D. The notebook highlights three features: hover popups with the point's values and channel, turning channels on or off by clicking the legend, and panning and zooming. Editing data or switching the x variable is not something the plot offers by itself.

**631.** D. The notebook says range_x= and range_y= set the x and y axis limits and take the minimum and maximum values; 10e6 is 10 million and 5e6 is 5 million. The data are not filtered, so points outside the limits still exist and can be reached by panning or zooming out.

**632.** C. The notebook says hover_name= adds a title to the popup based on the DataFrame column given. hover_data= adds extra values to the body of the popup, not a heading, and title= would set the title of the whole figure.

**633.** A, B, D. hover_name= puts the title column at the top of the popup, and hover_data= adds data in addition to the x and y values, so views, likes and the comment count all appear. hover_data does not remove the default values and has nothing to do with marker size.

**634.** C. A dictionary of True/False values gives finer control: False removes likes, views and channel_title from the popup, and True adds comment_count. The notebook describes this as removing all data except the number of comments, and hover_name still supplies the heading.

**635.** A, B, D. The notebook says Plotly can create interactive animations across a specified variable, here animation_frame='trending_month', so each month is one frame. The fixed ranges keep the axes identical from frame to frame. Small multiples would be a faceted figure, and no Dash code is involved.

**636.** C. With histnorm='probability' each bar shows the fraction of observations in its bin, so no bar can exceed 1. Fixing the y range also keeps the axis the same in every animation frame. The x values (views) are not rescaled, which is why range_x still runs to 5 million.

**637.** A. In the notebook the result of px.scatter() is assigned to fig, which is a Plotly Figure object; it is displayed with fig.show() and exported with fig.write_html(). It is not a Matplotlib object, so Matplotlib methods do not apply to it.

**638.** B. The notebook exports with the .write_html() method of the Plotly Figure object. write_image() is for static images, savefig() is a Matplotlib method, and the lecture shows no px.export() function.

**639.** A, B, D. The notebook says the export is standalone JavaScript that needs neither Python nor Jupyter and includes the data, the visual style and all the interactive features, so it can be embedded in a website. kaleido is only needed for static image export.

**640.** A, B, D. The notebook says static images (png, pdf) require the kaleido package and are saved with fig.write_image(). write_html() produces the interactive HTML export, and a static image cannot respond to the mouse.

**641.** D. px.scatter() returns a Plotly Figure, and fig.show() displays it, as in the notebook. savefig() belongs to Matplotlib; a Plotly Figure is saved with fig.write_image() (which needs kaleido) or fig.write_html().

**642.** B. The HTML export is standalone, needs neither Python nor Jupyter, and keeps the interactive features; the notebook says to open it in a browser, enjoy and share. PDF and PNG exports are static images, so hovering and zooming are lost.

**643.** A, B, C. The notebook calls sunburst charts hierarchical pie charts and says path= sets the hierarchy as a list of the variable for each level, here Company first and Platform inside each company. values= gives the sizes. Reversing the list would reverse the hierarchy, so the order matters.

**644.** C. px.treemap() accepts the same path= argument to specify the hierarchy, and the notebook's treemap call differs from the sunburst call only in the function name. Pivoting is what px.imshow() needs, and line_close= belongs to px.line_polar().

**645.** A, C. The notebook uses path=['Company', 'Platform'] with both px.sunburst() and px.treemap() to set the hierarchy. The polar functions take r= and theta=, and density_heatmap() takes x, y and z.

**646.** D. The notebook points out that the earlier Matplotlib radar plot needed a duplicate data point to close the loop, and that line_close= handles this in Plotly Express. It does not fill the shape or change the interactivity.

**647.** A, B, C. Polar functions take r= and theta= for the radius and angle dimensions instead of x and y, and color= separates the two channels. px.line_polar() makes a radar plot; the circular bar plot comes from px.bar_polar().

**648.** D. z='carat' names the variable to aggregate and histfunc='avg' asks for its average within each clarity and colour cell. A count would need no z variable, and a total or maximum would need a different histfunc.

**649.** A. The notebook says Plotly Express treats imshow() as a 2D pixel display, so, as with Seaborn, the data has to be arranged in the same format as the heat map; pivot() turns the long table into a colour-by-clarity grid. No rescaling of the values is required.

**650.** B. After pivot() the clarity columns are in alphabetical order (IF, SI1, SI2, ...). Selecting them with an explicit list reorders them from SI2 to IF, the natural order of clarity grades. All seven grades are kept and none is renamed.

**651.** A, B, C. In the notebook density_heatmap() is given x, y, z and histfunc='avg' on the unaggregated diamonds table, while imshow() is treated as a 2D pixel display (which can include rasterized images) and needs the data grouped and pivoted first. Saying that density_heatmap() needs a pivoted grid, or that imshow() aggregates by itself, swaps these roles.

**652.** A, B, D. The notebook says .plot() uses Matplotlib by default, that the course did not cover it because Seaborn offers a much better experience for Matplotlib-based plots, and that pd.set_option('plotting.backend', 'plotly') makes Plotly the backend. It is a pandas-wide option, so the same df.plot() call then yields a Plotly figure.

**653.** C. In the diagram seaborn (and pandas) are connected to Matplotlib, the focus of the course so far, while plotly is connected to the JavaScript hub, the topic the lecture turns to. This matches the statement that Plotly is built on JavaScript.

**654.** A. The summary says the interactive plots can be exported and embedded in websites since they are implemented in JavaScript. No Python or Matplotlib is involved in the browser, and the export keeps real interactivity instead of a recorded animation.

**655.** A, C. The notebook's introduction names sunburst charts, treemaps and other plots that are difficult to make with Matplotlib, and Plotly Express makes both natively with path=. Scatter plots, histograms and line plots were made earlier in the course with Matplotlib and Seaborn.

**656.** D. The notebook describes sunburst charts as hierarchical pie charts, with one ring per level of the hierarchy. Radar plots and circular bar plots are the polar plots made with line_polar() and bar_polar().

**657.** A. What Plotly Express adds is interactivity (hover labels, legend toggling, panning and zooming) that can be exported to JavaScript/HTML for the web. Seaborn also works from DataFrame columns with one-line calls, and a static printed figure makes no use of the interactivity.

**658.** A, B, C. Mouse-over popups are on-demand displays of information (annotating), turning a channel off excludes data from the display (filtering), and panning and zooming are navigating. Playing through animation frames is animating; participating would need the viewer to contribute data.

**659.** A, B, D. The summary calls Plotly Express a high-level API to Plotly, which is built on JavaScript, able to create interactive plots for nearly all the standard visualization types and to export them for websites. It is not built on Matplotlib, and the plots are interactive without Dash.

**660.** D. By default the hover popup shows a point's values and its channel, and the notebook notes this can be customized, which hover_name= and hover_data= do. The other steps do not change any default of a plot.


## L20 Plotly Dash

**661.** A, B, D. The notebook describes Dash as a library for creating Plotly dashboards that combine Plotly visualizations with HTML elements, and as a way to create web-based dashboards in Python. The callbacks in the lecture are ordinary Python functions, and static image export is done with kaleido, not Dash.

**662.** A, C, D. The three components are the Dash object, the layout and the callback function. Dash uses Plotly figures, not a Matplotlib canvas, and no HTML export step is needed because the app is served to the browser directly.

**663.** A. The notebook imports Dash, html, dcc, callback, Output and Input from the dash package. These names live in dash, not plotly, and the widgets are reached through dcc (for example dcc.Dropdown), not a dash.widgets module.

**664.** D. Dash(__name__) creates the Dash object, which the lecture describes as the dashboard. The layout is assigned afterwards to app.layout, and the callback is defined separately with the @callback decorator.

**665.** C. The lecture says the layout contains the components of the dashboard as a mix of html components and dcc widgets (Dash core components), for example an html.H1, a dcc.Dropdown and a dcc.Graph inside an html.Div.

**666.** A. The notebook states that Dash core components, or dcc, is what Dash calls its widgets, such as dropdowns, sliders and text inputs. The plots themselves come from Plotly, and styling is done with CSS passed through style dictionaries.

**667.** C. html.H1 is a level 1 header; its children field is the text it displays, and the style dictionary sets CSS values, here centring the text. A text box would be dcc.Input and a graph would be dcc.Graph.

**668.** A. The list gives the options and value= is the dropdown's current value, so comment_count is selected when the dashboard starts. The same value field is what the callback reads through Input('dropdown-selection', 'value').

**669.** C. Input('dropdown-selection', 'value') refers to the value field of the widget with that id, and the lecture says the callback is called with yaxis as the value of the dropdown menu. The id only identifies which widget to read from.

**670.** C. For Outputs, the named field of the widget is set from the function's return value, so the returned figure is displayed by the dcc.Graph with id 'graph-content'. Nothing is written to disk, and the dropdown is only read from.

**671.** D. The lecture explains that when a dropdown item is selected by the user, the callback function is called with the dropdown's value as its argument. Hovering over the graph and changes to df are not Inputs of this callback.

**672.** C. yaxis is 'likes', so the function groups by trending_date, takes the mean of likes and draws px.line with trending_date on the x-axis. It uses mean(), not sum() or count(), and channels are not involved.

**673.** D. The lecture says there is nothing special about these ids: they are just names we choose, like variable names. What matters is that Input() and Output() in the callback use the same ids as the layout.

**674.** D. The callback's Output must reference the id of a component in the layout, and the graph's id is 'graph-content', not 'graph'. The function name is free, the lecture's own dropdown uses a list of options, and a dropdown's selection is read from its 'value' field.

**675.** A, B, C, D. The lecture says Input and Output reference a specific field of their widget in addition to the widget id; Inputs pass that field's data as an argument and Outputs set the field from the return value. Ids are free names, so no prefix is required.

**676.** A, B, C. The Inputs map to the function arguments in order (dropdown to yaxis, text box to title), and the returned items map to the Outputs in order (title to the H1's children, the line plot to the graph's figure). A change to either widget triggers the callback.

**677.** B. The Outputs are listed as the header's children first and the graph's figure second, so the function must return the title first and the figure second; here they are swapped. The lecture's examples use two Outputs and two Inputs that both read 'value', with freely chosen argument names.

**678.** D. The H1 is created with children='Hello Dash', and the lecture says the header displays the text returned from the input text box because its children field is updated by the callback. Style and id are separate properties.

**679.** A. The lecture connects multiple widgets by adding them to the layout and connecting them to respective arguments in the callback function: a second Input for the text box, a second argument, and an Output for the H1's children with a matching return value. Widgets are never linked automatically, and ids are meant to tell components apart.

**680.** A, C, D, F. The notebook lists dcc.Dropdown(), dcc.Slider(), dcc.RangeSlider(), dcc.Input() for text input boxes and dcc.Checklist() for checkboxes. The easy mistakes are expecting the checkbox component to be called Checkbox and the text box to be called TextBox.

**681.** C. The lecture lists dcc.RangeSlider() for range sliders, which select a range with two handles. dcc.Slider() selects a single value, dcc.Checklist() is for checkboxes and dcc.Input() is a text box.

**682.** A, B, D, F. HTML elements such as Div, H1, Table, Tr and Td come from html, while widgets such as Dropdown, Input and Graph come from dcc. html.Dropdown and dcc.Div put the components in the wrong module.

**683.** A, B, C. The notebook highlights multi=True (multiple selections), clearable=True (a small x to clear a selection) and searchable=True (searching the options). style= takes a dictionary that sets CSS values, not a file path.

**684.** B. With a dictionary of options the keys are the values and the dictionary's values are the labels shown in the menu. This is why the dropdown starts with value='1' and the lecture's callback compares str(trending_month) with the selected value, not with a month name.

**685.** C. multi=True allows multiple selections, so the value arriving in the callback can be a list of months, while the starting value '1' is a single string. The function handles both cases, using 'in' for a list and '==' for a single value.

**686.** A. Every video of the top four channels is still plotted; the selection only changes the marker size (2 for selected months, 0.25 otherwise). Emphasizing selected items while keeping the rest is highlighting, whereas filtering would exclude the other months.

**687.** A, B, C. The notebook says Dash positions things in vertical order by default and that other arrangements need some form of HTML-style layout, such as a Table of rows (Tr) and cells (Td) with CSS widths in style dictionaries. Its example puts the dcc.Graph inside an html.Td, and no grid= argument is used.

**688.** C. html.Td is an individual cell of an HTML table; here it contains a dcc.Dropdown, and the style dictionary sets the CSS width to 50%. A row would be html.Tr and a header html.H1.

**689.** B. Each example ends with app.run(debug=True), which starts the dashboard. show() is the method used on Plotly figures, not on the Dash app.

**690.** A, B, C, E. The notebook says to copy the dashboard code into a Python script, run it, and open the address shown ('Dash is running on http://127.0.0.1:8050/') in a browser, remembering to include the imports and data reading. write_html() and kaleido are for exporting single Plotly figures.

**691.** B. This is the lecture's basic dashboard: a dropdown and a graph in the layout, connected by a callback that recomputes the data and returns a new figure. The other options produce a single figure, with no widget driving Python code.

**692.** A, B, D. The summary calls Dash a powerful way to create a dashboard using Plotly visualizations, good for web-based dashboards, and says building one requires familiarity with HTML and CSS to get the full power. Dashboards run outside Jupyter as a script, and the figures in them are still made with Plotly Express.

**693.** D. The lecture describes the callback as the function that connects widgets to the visualizations. The order of components is set by the layout, and data loading is ordinary pandas code outside the callback.

**694.** C. The Input names the dropdown's value field, so a new selection calls the function with that value; the Output names the graph's figure field, which is set from what the function returns. Data flows from the Input widget to the Output widget, and the layout is not rebuilt.

**695.** B. dcc.Graph is the widget in the layout that shows a figure; the callback's Output('graph-content', 'figure') fills it with the Plotly Express figure that the function returns. The plot is created by px.line(), the container is html.Div, and the decorator is @callback.

**696.** A. The layout is a mix of html components (html.Div, html.H1, html.Table and so on) and dcc widgets, the Dash core components such as dcc.Dropdown, dcc.Input and dcc.Graph. Styles are passed as dictionaries through style=, and callbacks come from the callback decorator.

**697.** B. The exported HTML is standalone JavaScript that includes the data and interactive features and needs no Python. A Dash dashboard is a running Python script (python app.py, opened at an address such as http://127.0.0.1:8050/) whose callback functions recompute figures when widgets change.

**698.** B. The lecture says that since Plotly runs on JavaScript, the visualizations are exportable outside of Python and Jupyter notebooks, which makes Dash good for web-based dashboards. Matplotlib, Jupyter and PDF play no part in that.

**699.** A, B, C. The Dash object is the dashboard, the layout contains its components, and the callback connects widgets to the visualization through Input and Output. app.run() starts the dashboard so it can be viewed, and dcc.Graph is the component that displays a figure; the data is read with pandas.

**700.** D. The layout only places the components on the page; it is the callback that connects a widget to the visualization. Without one, nothing ties the dropdown's value to the graph's figure, so the dropdown works as a menu but the graph stays as it is.


## L21 ipywidgets

**701.** C. The notebooks define ipywidgets (interactive Python widgets) as a library for adding interactive elements within a Jupyter notebook. Panning and zooming inside a figure comes from Matplotlib's own interactive mode, the standalone web application is Voila, and the JavaScript map package is Folium.

**702.** B. interact infers the widget from the type of the argument, and an integer produces a slider of integer values. A float (10.0) would give a floating point slider, a string a text box, and a list a drop-down menu.

**703.** D. By default the slider range is [-1 * x, 3 * x], so x=10 gives -10 to 30. To choose the range yourself you pass a tuple (min, max) or a triple (min, max, step) instead of a single value.

**704.** A, C, D. The notebook states the default range is [-1 * x, 3 * x], that a tuple (min, max) sets the range and that a triple (min, max, step) adds the increment, so the call shown is a slider from 10 to 100 in steps of 5. A list creates a drop-down menu, not a slider, and a boolean creates a checkbox.

**705.** A, C, E. Booleans create a checkbox, strings an input text box and lists a drop-down menu. A float creates a floating point slider (numeric text boxes such as FloatText must be created explicitly), and a dictionary also creates a drop-down menu, not radio buttons.

**706.** A. A dictionary creates a drop-down menu in which each item has a label and a value: the label is displayed to the user and the value is passed to the function. Choosing Green therefore passes 3, not the label and not a position.

**707.** C. A function with several arguments gets one widget per argument. The boolean gives a checkbox and the triple (min, max, step) containing floats gives a floating point slider from 0 to 50 in steps of 0.1. A tuple is a slider specification, not a list of drop-down items, and range sliders must be created explicitly.

**708.** B. widgets.fixed disables the creation of a UI widget for that argument, so only x gets a control (a checkbox) and y is always 20. It is the way to add interactivity to some arguments of a function but not others.

**709.** D. interact accepts a function as its first parameter and connects widgets to it so that the output values of the widgets are passed as the function's arguments. The widgets sit outside any figure, and the function is called again whenever a widget changes.

**710.** A, C, D. The notebook says the decorator form may benefit readability but must be located together with the function declaration, and its summary says it works very well for prototyping and exploratory coding. Decorated functions in the notebook take several arguments and use the abbreviated form, so the other two statements are false.

**711.** A. Filtering is about selecting the data that is displayed (what is in frame), while highlighting is about which data elements or values are given emphasis. The last option has the two definitions swapped.

**712.** C. The notebook points out that four channels have 16 possible combinations, which is far too many drop-down options, and instead uses a set of checkboxes so each item can be toggled individually. A drop-down with 'All' plus four channels cannot show exactly two channels.

**713.** B. The colours change because the data passed to Seaborn is different each time: a DataFrame containing different channels gets a fresh hue assignment. The notebook suggests explicitly creating the palette so each channel keeps its colour regardless of which channels are shown.

**714.** D. A drop-down of single channels filters to one channel at a time, so the viewer can no longer see all channels at once; the 'All' entry restores that view. A list always gives a drop-down, so the widget type is not the issue.

**715.** A, C. The notebook highlights first with size (a 'sizes' column of 2 or 1 passed to size=, as shown) and then with colour (selected month coloured by channel, everything else drawn in gray by a second scatterplot call). Dropping rows or changing what is in frame would be filtering, not highlighting.

**716.** A. description= acts as the label for the widget. The lecture notes that the variable name is often not meaningful to a user, so an explicit label makes the control's meaning clear; the function argument is still set by the keyword (month=).

**717.** A, C, D. Explicit widgets give more control through the other arguments widgets accept (description=, continuous_update=) and open up many more widget types than the handful interact can infer. They do not put controls inside the figure, which remains a limitation of ipywidgets, and nothing is cached.

**718.** C. The notebook says a set of radio buttons may be more suitable than a drop-down for the channel choice, but notes that radio buttons for the month selection might be too cluttered. RadioButtons accepted the months dictionary in the notebook, so that is not the issue.

**719.** B. By default, dragging a slider calls the function with numerous intermediate values, which causes lag for expensive code. With continuous_update=False, updates only occur when the mouse click is released. The Run Interact button belongs to interact_manual.

**720.** D. interact_manual works exactly like interact except that a manual Run Interact button is added that triggers execution. The abbreviated tuple still creates an integer slider from 1 to 99; it just no longer re-runs the function on every change.

**721.** A, C. The notebook gives exactly two options: set continuous_update=False on an explicitly created widget, or change from interact to interact_manual. widgets.fixed would remove the control altogether, and the other two options do not affect how often the function is called.

**722.** A, C, D. Users do not directly interact with elements in the visualization because the widgets live outside it, so mouse-over events and panning or scrolling inside the frame are hard to create. The notebooks connect several widgets of many types (checkboxes, text, drop-downs) to one function, so the other two statements are false.

**723.** A. IntRangeSlider and FloatRangeSlider have two positional buttons that let the user select a minimum and a maximum, and the widget passes the range as a tuple of values to the connected function. The function is called once per change with that tuple.

**724.** A, C, D. IntText and FloatText are numeric text boxes: the user types, but the output is restricted to numbers, and a spin box is added whose increment is set by step=. BoundedIntText and BoundedFloatText add min= and max=. Tuples are passed by range sliders, and these widgets must be created explicitly.

**725.** A, C, E, F. The notebook demonstrates Dropdown, RadioButtons, ToggleButtons, SelectionSlider, Select and SelectMultiple, each created with options=. BoundedFloatText is a numeric text box and IntRangeSlider selects a numeric range rather than an item from a list.

**726.** C. SelectMultiple is the selection widget for choosing more than one item. Dropdown, RadioButtons and SelectionSlider each let the user pick exactly one of the options.

**727.** B. DatePicker gives a pop-up date selection, and ColorPicker is an in-built colour dialog rather than a slider. Select and ToggleButtons are selection widgets for choosing an item from a list of options.

**728.** A, C, D. A widget can be created and stored as an object; by itself it is not connected to any function. It could equally be created beforehand and passed to interact. Because a widget has only one state even when displayed several times, the lecture advises not to reuse widgets.

**729.** D. Widgets have an event system (keyboard input, mouse clicks) and events can be registered to functions. Here on_click registers clicked, so each click prints the message into the Output widget out, which is displayed alongside the button.

**730.** A. interact stacks each widget one on top of the other. To arrange them differently the lecture creates the widgets explicitly and places them in container widgets (VBox, HBox, GridBox, Tab, Accordion), which can be nested.

**731.** C. interactive_output takes the function and a dictionary whose keys are the function's argument names and whose values are the widgets connected to those arguments. Labels come from each widget's description=, and the order in the row comes from the list given to HBox.

**732.** A, C, D. The lecture's four steps are: explicitly create each widget, place them in a container (HBox spans them horizontally), connect them to the function with interactive_output, and render everything with display. The container only controls placement; it does not call the function.

**733.** B. Each VBox is a vertical column: the left one holds the Y-axis drop-down above the title text box, the right one holds the checkbox above the slider. The HBox then places those two columns side by side.

**734.** A, C, E. The container widgets named are VBox and HBox (vertical and horizontal), GridBox (grid configuration), Tab (tabbed environment) and Accordion (expandable and collapsible section). ToggleButtons, DatePicker and SelectionSlider are input controls, not containers.

**735.** D. Containers can also hold output widgets. Wrapping the VBox of controls and the output of interactive_output in an HBox places them next to each other, giving a side-by-side interface.

**736.** A. TwoByTwoLayout is the convenience layout the notebook uses, with the keywords top_left, bottom_left, top_right and bottom_right. GridBox, Accordion and Tab are other containers but do not take these four keywords.

**737.** C. The IPython magic %matplotlib widget turns on Matplotlib's native interactivity (panning, scrolling and zooming), whose default backend relies on the ipympl library. %matplotlib inline is the magic that reverts to static images.

**738.** A, C, E. The interactive version adds panning, scrolling and zooming; %matplotlib inline reverts to static figures; and for Jupyter Notebook versions older than 7 the notebook suggests %matplotlib notebook. The lecture warns that behaviour varies with library versions and backend, and the feature is independent of interact.

**739.** A, C, D. Voila turns notebooks into standalone web applications by pre-calculating all the code in the cells and presenting the results as a nicely formatted webpage; you run the notebook with voila instead of Jupyter. It is not a magic command and has nothing to do with file formats.

**740.** A, C, E. The page lists basic form controls (sliders, checkboxes, text inputs), container controls (tabs, accordions, horizontal and vertical layout boxes, grid layouts) and advanced controls (maps, 2D and 3D visualizations, datagrids). Sliders, checkboxes and text inputs are the basic form controls.

**741.** B. IntRangeSlider has two positional buttons for selecting a minimum and a maximum and passes the pair as a tuple. IntSlider, BoundedIntText and Dropdown each return a single value, so two of them would be needed.

**742.** D. The list gives a drop-down menu, the boolean a checkbox, the integer triple (min, max, step) an integer slider, and the string an input text box. Radio buttons, toggle buttons and range sliders are never inferred; they must be created explicitly.

**743.** C. interact takes the function first and then the function's arguments as keyword parameters, so the keyword must be the argument's name: yaxis=[...], as in the notebook. A list of strings does create a drop-down, and plotting inside the function is exactly what the notebook does.

**744.** B. dict(zip(...)) builds a dictionary whose keys are the month names and whose values are the month numbers. A dictionary gives a drop-down that displays the labels (keys) and passes the values, so the function can compare month directly with trending_month.

**745.** A, C, E. value, min, max and step set the starting value and range; continuous_update=False means updates only occur when the mouse click is released; description= sets the label, replacing the default argument name. A Run Interact button belongs to interact_manual.

**746.** A, C, D. A list creates a drop-down, here with 'All' plus the four channels. Choosing a channel changes which data is passed to the plot, which is filtering; highlighting would keep everything in frame and emphasise the selection. A drop-down picks one entry, so combinations of channels need checkboxes.

**747.** A, C, D. A tuple of two integers gives a slider with that minimum and maximum, a Boolean gives a checkbox, and widgets.fixed disables the widget for an argument and passes the fixed value. The range -20 to 60 is what a bare integer y=20 would produce.


## L22 Spatial data

**748.** A, C, D. A choropleth shows spatial data by partitioning space into defined regions (countries, provinces, cities) that together form the landscape, each coloured by a quantitative variable. Sized dots describe a proportional symbol map, and nothing requires equal-area regions.

**749.** A, B, D. The slides say choropleths are useful for spatial patterns (the feeling tone) and less useful for reading precise values, though direct labels are an option when regions are few. Unnecessary geographic details such as roads should be left out, and exact comparison is not their strength.

**750.** B. The lecture says including a detailed map in the background may be an option, but you should not include unnecessary geographic details that add no value to the interpretation, giving roads as a possible example. It does not ban backgrounds outright.

**751.** C. Two hues meet at a neutral midpoint placed on the national average, so the map immediately separates below-average tracts (green, the dense city core) from above-average ones (orange, the suburbs). A sequential scale would use a single progression and lose that reference point.

**752.** B. Choropleths are useful for spatial patterns and less useful for reading precise values; with thousands of small municipalities and three shades per direction, only the pattern of growth and decline can be read. The variable is a rate of change, not an absolute population count.

**753.** D. Because a region is filled with one colour, the map assumes its single value is representative for the whole of that spatial region. That is why the choice of granularity (province versus county, for example) matters.

**754.** B. A choropleth assumes each value is representative for its whole region. At state level a single colour averages over very different counties, so finer granularity reveals structure that the coarse map hides.

**755.** A. The lecture warns against displaying data that is the consequence of population: raw counts simply reproduce the population map, lighting up the big cities. Converting to a relative measure such as a rate per person gives the informative version.

**756.** C. Dividing by population gives athletes per person, a relative measure. The slides warn against displaying data that is a consequence of population, which a raw athlete count largely is.

**757.** A, C, D. Representing the Earth's curvature on a flat plane is a challenge: the surface of a sphere is a 2D surface in a 3D space (not the reverse), there are many ways to project it, and mapping it to flat Cartesian coordinates can introduce errors.

**758.** D. The slide shows the globe projected onto a cylinder, a cone or a flat plane, each then laid out flat: the cylindrical, conic and planar families. Mercator is cylindrical, Lambert conformal conic is conic and the azimuthal projection is planar.

**759.** B. Mercator is a cylindrical projection whose cylinder surface is unrolled into a flat surface, and it greatly exaggerates areas far from the equator such as Antarctica. The other options describe the azimuthal, Mollweide and Lambert conformal conic projections.

**760.** C. These are the annotations on the Mollweide slide, whose elliptical outline is also the standard picture of the cosmic microwave background. Mercator exaggerates polar areas, the azimuthal projection is planar, and Lambert conformal conic is the conic projection used by EPSG:3347.

**761.** A, C, D, F. The azimuthal projection is planar, keeps distances from a chosen centre point proportionally correct, is accurate near the centre and severely distorted at the edge, and is the map on the UN flag. Google Maps uses Web Mercator, and accurate area proportions are the property noted for Mollweide.

**762.** A. Web Mercator (EPSG:3857, as in Google Maps) is cylindrical, so parallels and meridians form a rectangular grid and the far north is stretched. EPSG:3347, the Lambert conformal conic system used by Statistics Canada, gives the curved, fanned-out shape.

**763.** D. The Earth is spherical but not a perfect sphere, and the lecture notes that even this small difference matters greatly if you care about precise positions. This is why an Earth model such as WGS 84 is part of a coordinate reference system.

**764.** A, C, D, F. WGS 84 is an Earth model: an ellipsoid with corrections from local gravity measurements (satellites, ground measurements, Doppler), used by GPS and globally consistent to within 1 m. It is not a projection, and the datum with better accuracy for North America is the North American Datum.

**765.** B. The notebook says a CRS determines how points on the Earth's surface map to a 2D visualization and has two parts: a 3D Earth model and a projection method. The slides present the same idea as two steps, choosing the Earth model and choosing the projection.

**766.** A, B, C. EPSG:3347 combines the North American Datum (NAD 83), which gives better accuracy for North America, with a Lambert conformal conic projection, and is favoured by Statistics Canada. The notebook notes it looks reasonable for North America because it is intended for Canada; Folium's only CRS is EPSG:4326.

**767.** A, C, D. A shapefile is a collection of files: .shp (shapes), .shx (index into the .shp), .dbf (associated quantitative data) and the optional .prj, which holds the projection and coordinate reference system.

**768.** D. Geographic data stored as a shapefile is really a collection of files. The .shp holds only the geometrical shapes; the .shx index and the .dbf with the associated quantitative data are also needed, with .prj optional for the CRS.

**769.** B. Slicing operations that include the geometry column return a GeoDataFrame, whereas those that do not return a regular pandas DataFrame. Selecting the geometry column on its own gives a GeoSeries.

**770.** A, C, D. GeoPandas adds GeoDataFrame and GeoSeries, which are pandas DataFrames and Series with a special geometry column holding each region's polygonal shape. Its plot() is built on Matplotlib; the JavaScript-based package is Folium.

**771.** C. To load a geodatasets data set you first retrieve it from the web (if not done previously) and get the local file path; GeoPandas then reads from that path with read_file. get_path itself returns a path, not a GeoDataFrame.

**772.** B. GeoDataFrame.to_file writes a shapefile by default (gdf.to_file('countries-write.shp')) and other formats when a driver is given, such as driver='GeoJSON'. to_crs changes the coordinate reference system and does not write files.

**773.** D. gdf.plot() returns a Matplotlib Axes, so all the regular Matplotlib operations apply; restricting the x and y limits zooms the view to North America. The data and its CRS are unchanged.

**774.** A. A left merge keeps all rows of the left table (the map). Countries that never participated, such as Greenland in the notebook, have missing values after the merge, and the notebook fills in 0 for them.

**775.** A, C, D. To make a choropleth with GeoPandas you specify the column of the GeoDataFrame that should colour the map; cmap picks the colour map and ax the Axes to draw on. The result is a static Matplotlib plot, and a choropleth encodes a quantitative variable.

**776.** C. plot() with no column simply draws the shapes; the notebook remarks that so far all that has been drawn is a map. It becomes a choropleth once a column is passed to colour the regions by a quantitative variable.

**777.** B. The first plot call draws the underlying map in white with black borders; the second draws the centroids with markersize scaled by the quantitative value. The notebook calls this a proportional symbol map, in some sense a scatterplot drawn over the map.

**778.** D. gdf.centroid computes the centroid of each polygon in the geometry column and returns them as a GeoSeries of points, which the notebook then plots as the locations of the proportional symbols.

**779.** A, C, D. to_crs changes the coordinate reference system: EPSG:3857 still uses WGS 84 as its Earth model but uses Web Mercator as its projection, and the polygons in the geometry column change values to accommodate the new CRS. Other columns are untouched, and gdf.crs reports the new system.

**780.** A. The notebook notes that this CRS only contains the Earth model, so GeoPandas just plots the latitude and longitude coordinates directly into an x-y plane without doing anything more complicated.

**781.** A, C, D. The notebook lists EPSG:3857 as Web Mercator, ESRI:54009 as Mollweide and ESRI:54032 as the global azimuthal (equidistant) projection. EPSG:3347 is the Statistics Canada system (NAD 83 with a Lambert conic projection), and EPSG:4326 is the latitude and longitude system that Folium uses.

**782.** C. ESRI:54009 is the Mollweide code, so to_crs converts the geometry to WGS 84 with a Mollweide projection, and plot with a column name colours each country by Athletes. Web Mercator would be EPSG:3857 and the azimuthal projection ESRI:54032.

**783.** B. Each to_crs recomputes the coordinates in the geometry column. The notebook warns not to change CRS multiple times in a row as it may introduce errors, and attributes any visual artifacting in the later Folium map to these repeated changes.

**784.** A, C, D. Folium's backend is JavaScript (Leaflet), so it is not part of the Matplotlib ecosystem; its default tiles come from OpenStreetMap and the map can be panned and zoomed. A stated limitation is that Folium only uses EPSG:4326 and this cannot be customised.

**785.** C. folium.Map creates the map; location gives the centre (here latitude 47.6, longitude -52.7) and zoom_start the starting zoom level. The viewer can then pan and zoom away from that starting view.

**786.** A. Different tilesets are available in Folium. The default uses data from OpenStreetMap, and the notebook gives tiles="Cartodb Positron" as another option. The backend and the CRS stay the same.

**787.** D. key_on tells Folium which part of the GeoDataFrame or GeoJSON is used to link to the quantitative data. With a GeoDataFrame it is typically feature.properties.column_name, where the column is the identifier (here the NOC country code).

**788.** A, C, D. geo_data is the geographic data and data the quantitative data; the notebook passes the same GeoDataFrame for both. columns holds the linking code and the quantitative column, and the Choropleth object must be added to the map. fill_color is the colour map name, not a column.

**789.** B. The notebook stresses that key_on is a critical argument and that it starts with 'feature.'; for a GeoDataFrame it is typically feature.properties.column_name. columns must list both the identifier and the value column, and fill_color is a colour map name.

**790.** D. A stated limitation of Folium is that it only uses EPSG:4326 for its CRS, with no ability to customise it, unlike plots made with GeoPandas where to_crs controls the projection. Folium can take a GeoDataFrame directly, so the file format is not the obstacle.

**791.** B. Grouping by NOC and applying nunique counts the distinct athlete IDs for each country; reset_index turns NOC back into a column and rename gives the count the name Athletes. This is the table that is then merged into the GeoDataFrame on NOC.

**792.** A, C, D. The base map is drawn first, then the centroids of the polygons are plotted on the same Axes with markersize proportional to the Athletes column. Every dot has the same colour ('#bb0000'), and the positions come from gdf.centroid, not from capital cities.

**793.** A, C, D. on='NOC' links the tables, how='left' keeps every country of the map, and fillna(0) replaces the missing values of countries without Olympic data by 0. Dividing by pop_est, the population estimate, gives athletes per person, not per unit area.

**794.** A, C, D. The lecture warns against displaying data that is a consequence of population, against unnecessary geographic detail such as roads, and notes that choropleths assume each value is representative for its whole region. Provinces are exactly the kind of defined regions a choropleth colours by a quantitative variable.

**795.** B, C, E. EPSG:3857 combines the WGS 84 Earth model with the Web Mercator projection, the projection used by Google Maps. Statistics Canada favours EPSG:3347, and accurate proportions of areas are the property of the Mollweide projection; Mercator-type projections exaggerate areas far from the equator.

**796.** B, C. The identifier column is named in two places: columns, whose first entry is the code used for linking, and key_on, which points at the same property of the geographic data (feature.properties.column_name). The colour map, legend title and data source do not refer to the column name.

**797.** A, B, D. Mercator (and Web Mercator) is cylindrical, Mollweide is pseudo-cylindrical and the azimuthal projection is planar. The Lambert conformal projection used by EPSG:3347 is conic.


## L23 Composition and finishing touches

**798.** A. The lecture says to resist the temptation to render a 2D visualization in 3D: in the majority of cases it is, at best, unnecessary and, at worst, hugely distorting. Unnecessary 3D does not help interpret the data.

**799.** A, C, D. 3D adds nothing to interpretation and can distort the perceived relative size of items through perspective, because closer items appear larger; people judge lengths best in planar space. The lecture's own bad examples are 3D bar and pie charts of categorical data, so the other statements are not its reasons.

**800.** B. The chart is an example of unjustified 3D: tilting and extruding the pie makes near slices appear larger and far slices smaller than the data warrant. The labels here do sum to 100%, and zero baselines and log scales are bar and axis issues.

**801.** A, C, D. Switching between concurrently displayed views has a much lower cognitive load than comparing to a previous view held in limited short-term memory. Hence side-by-side displays instead of interactive switching, and a sequence of frames instead of animation, which allows quick visual hopping between frames.

**802.** D. Comparing with a previous view relies on short-term memory, a limited resource. Displaying a sequence of frames instead of animating them allows quick visual hopping between concurrently visible frames, which has a much lower cognitive load.

**803.** C. The lecture states that a viewer's level of irritation will non-linearly increase with the slowness of the interactive update, and the curve bends upward. This is why the latency of interactive features is described as immensely important.

**804.** A, B, C. The lecture's targets are about 0.1 seconds (reaction speed) for visual updates and a few seconds for larger, complex tasks, and the user should never be left wondering whether an action registered. It calls latency immensely important for interactive features in general.

**805.** B. Visual updates should take about 0.1 seconds, and irritation grows non-linearly with latency. (Lecture 21 offers remedies such as continuous_update=False or interact_manual.) The other principles concern concurrent views, context versus detail, and honesty with data.

**806.** A, C, D. There is often a need to balance a view of the big picture, which provides context, with the need to see details. The overview comes first and gives broad awareness; zooming and filtering then supply the specific quantitative details.

**807.** C. A zoomed out view of all the data is often a good first visualization because it gives context and the overall feel of the data; zooming and filtering then provide the details. Opening on the detail leaves the viewer without the big picture.

**808.** A, B, D. Logarithmic scale axes increase each major tick mark by a factor of 10 (one order of magnitude) rather than by equal sized intervals, which is what makes data spanning several orders of magnitude readable. Far from hiding small values, a log axis makes them visible next to large ones.

**809.** B. On a linear scale the largest value sets the axis, so values several orders of magnitude smaller collapse onto the baseline. The slide's log-scale version shows all four bars, with each major tick a factor of 10 above the last.

**810.** C. The data are identical in both plots; only the axis changes. Because views span many orders of magnitude, the linear axis squeezes the distribution into the first bins, while the log axis reveals its shape, illustrating that log axes may highlight important features.

**811.** A. The annotations read 'mean of log' at the peak and 'actual mean' further right. The ordinary mean is pulled towards the very large view counts, whereas the mean of the logged values sits at the centre of the distribution as drawn on the log axis.

**812.** A, B, D, E. Log axes may highlight important features, but not everyone is comfortable with them: they are familiar in scientific contexts, need thought for non-technical audiences, and can be made friendlier with human readable tick labels instead of powers of ten. Nothing makes them a default.

**813.** B. On a log axis each major tick is a factor of 10 above the previous one, so 10, 100, 1000 and 10,000 are evenly spaced; the example on the slides labels its axis 'Number of ratings (log scale)'. On a linear axis those values would be at very unequal distances.

**814.** A. Viewers are more likely to interpret a value as part of the underlying distribution if it lies within the bar, even though both points are equally far from the average. This is why the lecture says to be careful using a bar plot to display the average of a distribution.

**815.** A. The lecture recommends plotting the actual distributions instead of the averages, if possible. Truncating the axis and adding 3D both violate other best practices, and averages are not parts of a whole.

**816.** B. A pie always fills the full circle, so if the parts sum to 65% then 32% occupies about half of the pie. Parts that do not sum to 100% distort the part-to-whole comparison a pie chart is meant to show.

**817.** A, C, D. 32 + 9 + 8 + 6 + 6 + 5 = 66, so the slices are stretched to fill the circle and the 32% slice looks like about half of it; the 3D tilt adds perspective distortion on top. There are no axes or bars in a pie chart.

**818.** A. With the baseline at 500 the drawn bar heights are 43 and 114 units, so the second looks well over twice as tall although the value rose by 14%. The lecture says not to start bar plots at a non-zero value because it causes misinterpretation.

**819.** A, B, C, E. The rule is specific to bar plots, where the bar length encodes the value and a non-zero baseline misrepresents it. The lecture explicitly says other scales are ok for line plots and scatter plots.

**820.** A, B, D. Securing and maintaining the trust of the audience is vital: it is hard to secure, easy to lose, and losing it means losing the audience. When a visualization is misread, either the viewer leaves with the misunderstanding or is unhappy about the effort required to correct it.

**821.** A, C, D, F. The visualization should reflect the data: be consistent in how area, size, scale or colour relate to it, don't truncate bars, avoid 3D unless required, make pie charts sum to 100%, and choose an appropriate aspect ratio for line plots. Alphabetical order and shrinking differences are not on the list.

**822.** B. Because the y axis is inverted, moving down the page means more deaths, yet most viewers read a falling line as a decrease. This is the lecture's example of a visualization that misleads, intentionally or not, and so loses integrity.

**823.** A. Viewers read a longer bar as more of something, but the encoding is reversed (a low rank means high importance), and the baseline is 1.00 rather than zero, so bar lengths do not reflect the values. The visual impression contradicts the data.

**824.** A. The lecture says to use an appropriate aspect ratio for line plots, as it affects the perceived steepness. A tall narrow frame makes changes look dramatic and a wide flat one makes them look gentle, although the data are identical.

**825.** A, C, D, F. The list is: don't approximate, don't fudge numbers, don't make up data, double check your data source, and double check that the data is correct and makes sense given the field. Visualizations assume an inherent level of effort and trust with the creator, which must be upheld.

**826.** D. Scatter and bubble plots are grouped under correlations. Heat maps and radar plots are under comparisons (with bar and polar plots), Venn diagrams under hierarchies, and line plots are the chart for trends.

**827.** A, C, D, F. Distributions: histogram, box plot, violin plot, strip plot, swarm plot, rug plot and contour plot. The radar plot is listed under comparisons and the dendrogram under hierarchies.

**828.** B. Part-to-whole lists pie chart, treemap and sunburst; hierarchies lists treemap, sunburst chart, dendrogram and Venn diagram. Treemaps and sunbursts show both the nesting of categories and their shares.

**829.** C. Sankey and chord diagrams show flows and links between entities and are grouped under connections. Spatial contains the choropleth map, comparisons the bar plot, heat map, radar and polar plots, and trends the line plot.

**830.** C. Standard types are just building blocks, and the majority of visualizations are built from them. The lecture compares them to a base class that you extend, leaving room to be creative in how they are constructed, designed or used together.

**831.** B. The individual circles are a swarm plot and the bar marking the quartiles and median is a box plot; the slide is annotated 'swarm + box'. It is an example of extending standard building blocks into an original design.

**832.** C. The slide is annotated 'filling between line plots': the curves are ordinary line plots of time against date, and shading the regions between them produces the daylight, twilight and night bands. Creative styling turns a standard building block into a unique visualization.

**833.** A, C, D, F. Composition entails the final aspects of the visualization design, and its key aspects are layout, arrangement, sizing, fonts and whitespace. Projection belongs to spatial data and latency to interactivity.

**834.** B. Variation in position and size implies meaning: a larger chart implies greater importance and a chart positioned on top draws extra attention. The purpose of layout is to establish a hierarchy of meaning and importance.

**835.** A, C, D, E. Controls belong near what they control, legends must not hide elements (consider positioning them outside the frame if needed), annotations read top to bottom in order of importance, and titles go at the top with footnotes and methods at the bottom.

**836.** D. Legends should not hide elements of the visualization, and the lecture says to consider positioning them outside the frame if needed. The finishing-touches example makes the same change, moving a legend that overlaps the plotting area to the outside.

**837.** A. Arrangement is the ordering and direction of the displayed data, for example how categories are sorted. Placing charts relative to each other is layout, typeface is fonts, and empty space is whitespace.

**838.** A, B, C, E. The five options are alphabetical, chronological, locational, ordinal and ranked. Locational sorting shows relative rather than fixed location relationships and is described as relevant when you are not using a spatial mapping visualization type, the opposite of the false option.

**839.** D. Ranked ordering is described as the most common and useful: viewers can easily compare the ranked ordering of categories and, for bar plots, see directly which category has the largest or smallest value.

**840.** B. L, M, S, XL, XS is alphabetical order, the common default. Sizes are ordinal data, and an ordinal arrangement (XS, S, M, L, XL) reflects their inherent ordering, which the lecture calls particularly useful for such data.

**841.** C. Ordering categories by where they are is a locational arrangement. It conveys relative location relationships and is relevant precisely when the data is not being shown with a spatial mapping visualization type.

**842.** A. The key takeaways are that charts with overlapping lines require extra attention, that you must decide which features are placed on top and which underneath, and that creating an arrangement that avoids visual clutter is important.

**843.** A, B, C. Small visualizations still show variation in size, position and colour; what suffers is the legibility of small text. Interactivity can be great for switching views to maximise space, but the lecture says it is not always the answer, since side-by-side displays may be clearer.

**844.** B. The lecture says not to be afraid of small visualizations and that it is easier to visually compare items that are concurrently displayed than to remember and compare to a previous view. A drop-down would force the viewer to rely on memory.

**845.** A, C, D. Decisions about text concern not just what to include but how it should look. Some fonts read better for text and others for numbers; size, bold, italics and capitals signal importance just as variation in colour does; and font changes should be limited where possible.

**846.** A. Variation in size, bold, italics and capitalization suggests greater importance, so styling equivalent labels differently implies distinctions that are not in the data. The lecture's guidance is to limit font changes where possible.

**847.** A, C, D, E. The lecture calls whitespace a powerful friend: it increases legibility, acts like punctuation to break up content that needs a momentary pause, and can be used more extensively across larger regions to create impact. Dense packing causes visual clutter.

**848.** D. The slide marks the version with white divider lines as the good one. The dividers make segment boundaries visible without relying on colour differences alone, and the lecture cites the example as one way to make a design accessible to a broad audience.

**849.** A, C, D. The lecture recommends colour-blind safe palettes (its example is Okabe-Ito, with red-green marked as not recommended), notes that dyslexia affects 3-7% of the population, and asks whether rotated text could be replaced by shorter labels. Dyslexia-friendly text uses clear, simple fonts with good spacing and high contrast.

**850.** A. Under accessible design the lecture asks you to consider your choices of rotated text and whether you can use shorter labels instead; its example replaces the rotated continent names with two-letter codes.

**851.** D. With bars sharing a baseline the ratio of A to B can be read from their lengths, whereas comparing the areas of two circles is much harder to do accurately. The lecture elsewhere notes that people are best at judging lengths in planar space.

**852.** D. Finishing touches come after the story in the data is identified, a design is decided to communicate it, and a working visualization is implemented. They then focus on the final composition of position, arrangement, annotations, colour and other stylistic components.

**853.** A, B, D, E. Finishing touches are small, precise adjustments to the final composition, not changes to the data. The lecture asks for a commitment to thoroughness and precision right through to the end, because these touches can mean the difference between clear agreement with your story and a dozen questions that derail it.

**854.** A. The polished version has more whitespace and better balance, the legend placed outside the plotting area, consistent typography and alignment, and a cleaner, more focused presentation. The data are untouched; only the composition is refined.

**855.** A, C, D, F. Comparisons: bar plot, heat map, radar plot and polar plot. The scatter plot is listed under correlations and the treemap under part-to-whole and hierarchies.

**856.** A, C. The 3D effect is unnecessary for 2D data and can distort the perceived bar heights, and a bar plot with a non-zero baseline exaggerates differences. There is no pie chart, and showing all four quarters concurrently is what 'eyes beat memory' recommends.

**857.** A, B, D, E. Layout is about the position and size of chart elements: differences in either imply meaning, larger suggests more important, and top placement draws attention. The aim is a deliberate hierarchy of meaning and importance, not uniformity.

**858.** A, C, D. Data spanning many orders of magnitude is hard to show on a linear axis, and a log axis may highlight important features. Not everyone is comfortable with log scales, so the audience must be considered and human readable tick labels help. Removing data would break the integrity of the data.

**859.** A, C, D. The lecture treats standard types as building blocks, like a base class to extend, and its examples (swarm plus box plot, filling between line plots, a KDE plot) are creative combinations and stylings of them. Nothing requires abandoning standard types, and 3D should be avoided unless justified.


## L24 Vector graphics

**860.** A, C, D. A rasterized graphic is a grid of square pixels with the colour of each pixel specified. Being described by geometric shapes and having no inherent resolution are the defining properties of vector graphics.

**861.** A, C, D, F. Jpg, png, bmp and gif are all rasterized (pixel) formats. SVG and EPS are vector graphics formats, along with PDF and AI.

**862.** C. A raster image has a fixed number of pixels, so enlarging it means resampling with interpolation, which makes it look softer or blurred. Re-rendering from shapes at any zoom is what vector graphics do.

**863.** A. Raster images are often compressed to reduce file size. Lossless compression keeps all the image information exactly, while lossy compression gets smaller files by removing some information, which can reduce visual quality.

**864.** A, C, D. Lossy compression removes information to shrink the file, and the price is artefacts (blockiness, blurring) that show most in fine details and edges. Preserving everything is the definition of lossless compression, and compression never converts a raster image to vector form.

**865.** D. Vector graphics avoid the limitations of raster images by describing a scene with geometrical shapes, for example a square with a specified size and colour, or points, lines and text. They do not specify the colour at each pixel.

**866.** A, B, D, E. Vector graphics are resolution independent, but monitors and projectors have a resolution in pixels, so the graphic is rasterized for display, only for the part being viewed and at the device's highest possible resolution. Blurring through interpolation is the behaviour of raster images.

**867.** B. A vector file holds geometric descriptions, not pixels, so there is no image-specified resolution. Whatever portion is viewed is rasterized at the highest resolution the device allows, which the lecture summarises as the implication: infinite zoom.

**868.** C. The common vector formats listed are SVG, PDF, EPS and AI, which store the scene as geometric descriptions (shapes, paths, text, styles) rather than pixels. PNG, JPG, BMP and GIF are rasterized formats.

**869.** A, C, E. Raster graphics suit continuous, real-world imagery: natural scenes and photographs, complex continuous detail such as textures and shading, and imaging data such as medical or satellite images. Charts, diagrams and logos have geometric structure and are better as vector graphics.

**870.** D. The slide's key takeaway is to use raster graphics for real-world, detailed imagery and vector graphics for plots, diagrams and other graphics made of geometric elements, including scalable graphics needed at multiple sizes such as slides and print.

**871.** B. Matplotlib can save to many common file types of both vector and rasterized formats, and get_supported_filetypes() on the figure canvas lists them. It reports what is possible, not what has been saved.

**872.** A. savefig writes the figure in the format given by the file name, and PDF is one of the vector graphics formats Matplotlib supports (with SVG and EPS). The lines, text and frame are stored as geometric objects rather than pixels.

**873.** A. A vector format stores the information for every plotted element, so 72,384 points mean 72,384 stored objects even though most overlap and are not visible. The PNG stores only the pixel colours of the rendered image, whose size does not depend on the number of points.

**874.** B. rasterized=True tells Matplotlib that those plot elements should be saved in a pixelated way when the figure is written to file. The points become an embedded image, while the text, frame box and other elements stay as vectors and keep their high resolution.

**875.** A, C, D. Rasterizing specific elements embeds them as a pixel image in the vector file, which saves file size and renders quickly for very large data sets. Seaborn simply forwards the argument to Matplotlib. The file is still a PDF, and text and axes remain sharp vectors.

**876.** A. pd.concat([df_master] * 100) makes a data set 100 times larger, yet with rasterized=True the saved PDF is still only about 60 kB. The size of the embedded pixel image does not grow with the number of points drawn.

**877.** D. dpi means dots per inch, so a 9 x 6 inch figure at 600 dpi is 9*600 by 6*600 = 5,400 x 3,600 pixels. At dpi=100 the same figure would be 900 x 600 pixels.

**878.** A. The pixel size is the figure size in inches multiplied by the dots per inch: 8*300 = 2,400 wide and 4*300 = 1,200 high. figsize is given as (width, height), so the image is wider than it is tall.

**879.** B. A dpi of around 600 is what the printing industry uses for high-quality prints, while around 100-200 is sufficient for everyday use. Higher dpi means more pixels and a larger file.

**880.** C. The dpi sets the pixel resolution of the rasterized part (900 x 600 versus 5,400 x 3,600 pixels), which affects file size: the notebook found the 600 dpi file approximately 10 times larger. Although there are 36 times as many pixels, the file does not grow by that exact factor.

**881.** D. dpi controls the pixel resolution of rasterized content. Without rasterized=True the scatter points are all stored as vector objects (position, size, colour for each), which is what makes the file large; rasterizing the points is the lecture's fix, and then dpi sets their resolution.

**882.** B. Rasterizing only the points keeps the benefits of vector graphics for the text, frame and axes while giving the file size saving and quick rendering of a pixel image. A JPG loses the crisp text, dpi alone does nothing without rasterized content, and plotting 1,000 rows changes the data shown.

**883.** D. PNG is a rasterized format, like JPG, BMP and GIF. PDF, SVG and EPS are the vector graphics file types the lecture says Matplotlib can save to.

**884.** A. The lecture advises saving to both a vector graphics file format and a pixel file format (and ideally keeping the code and data too). A vector file can always be converted to a rasterized form, but the reverse is not true, and high-quality printing uses about 600 dpi.

**885.** A, B, D, E. Conversion is one-way: vector to raster is always possible, but the reverse is not true. Hence the advice to use vector graphics when possible, save both kinds of file, and keep the code and data.

**886.** B. Vector graphics can be tweaked in a vector graphics editor to add finishing touches, such as adjusting styles, refining labels, improving the layout and adding annotations, because the elements remain separate editable objects.

**887.** D. Vector graphics are resolution independent; only when they are displayed on a screen, which has pixels, are they converted to a pixel format, and this process is called rasterization. Matplotlib can also rasterize selected elements when saving to a vector file.

**888.** A, C, D. A 9 x 6 inch figure at 100 dpi gives a 900 x 600 pixel image for the rasterized points, while the text and frame stay as vectors inside the PDF. A higher dpi means more pixels and a larger file (about 10 times larger at 600 dpi in the notebook).

**889.** A, B, D. A vector file records the position, size and colour of all 72,384 points, which made the PDF about 25 times larger than the PNG. Rasterizing just the points gives the file size saving and quick rendering of a pixel image while text and frame stay sharp vectors.

**890.** A, C, E. A raster image has a fixed pixel grid, so zooming resamples it and loses detail; lossless compression preserves the stored pixels but does not add resolution. A vector file has no inherent pixel resolution and is rasterized for display at the highest resolution the device allows.

**891.** A, B, D. dpi is dots per inch: the number of pixels per inch of figure, so the figure size in inches is unchanged while the pixel count grows. About 600 dpi is used for high-quality printing, and 100-200 is described as sufficient for everyday use.

**892.** A. savefig's dpi argument sets the dots per inch of rasterized content, and around 600 dpi is what the printing industry uses for high-quality prints. A dpi of 100 is in the everyday range, rasterized is a True/False switch on plot elements, and figsize sets the size in inches when the figure is created.


## A1 Assignment 1

**893.** A, C, D, E. The assignment lists these elements: x is the ratio of coastal length to area, y is the percentage of plastic waste emitted into the oceans, points are coloured by annual rainfall with a colourbar, and both axes use a log scale. Point size is not used, and area appears only inside the x ratio.

**894.** B. The percentage emitted is the emitted amount divided by the total mismanaged waste, times 100. For Albania, 1565 / 69833 × 100 = 2.24, which matches the provided 'Ratio ME/MPW' column that the assignment says may be used to verify the calculation.

**895.** A. Passing a column of numbers to c= colours each point by its value using the default colour map ('viridis', as the assignment specifies), and fig.colorbar() draws the scale that lets readers decode the colours, here labelled 'Rainfall [mm / year]'. Size would be set with s=.

**896.** B. set_xscale('log') and set_yscale('log') change the scale of each axis. set_xlim() sets the numeric range, set_xticks() the tick positions and set_xlabel() the axis title, so none of those changes the scale.

**897.** B. The data cover five or more orders of magnitude on x and three on y. On linear axes almost every point would be crushed against the origin; a log scale gives each power of ten the same space, so the pattern across all countries is visible. The data themselves are unchanged.

**898.** C. The assignment states that countries with a higher ratio of coastal length to land area, and that receive higher annual rainfall, tend to have a larger percentage of their mismanaged plastic waste end up in the oceans. The plot shows shares of waste, not totals.

**899.** A. The instructions say the borders around the frame of the plot are called 'spines'. Question 2 then asks for the left, bottom and right spines to be removed.

**900.** A. ax.spines is indexed by side name, and set_visible(False) hides a spine. The loop hides left, bottom and right, leaving only the top one, which is what Question 2 asks for, since its x-axis ticks and labels sit above the plot.

**901.** A. The assignment says a connected dot plot shows quantitative values for different categories of items, with each item containing a secondary categorical breakdown; each dot is a data point and the dots are connected by a line. The other options describe a scatter plot, a stacked bar plot and a line plot.

**902.** B, C, D, F. The assignment says the connection helps comparison within a single item by displaying the difference (delta) between data points, in addition to comparison across items, and that the chart is useful for high/low or targeted/realized values, with more than two sub-categories possible. Time on the x-axis and binned counts are not part of the definition.

**903.** A, C, E. The list of requirements includes correctly coloured dots, ordered and positioned category labels on the y-axis, correct x-axis ticks placed above the plot, removal of the left, bottom and right spines, and the title. The colourbar and log scales belong to Question 1.

**904.** D. ax.xaxis.tick_top() moves the x-axis ticks and their labels to the top of the Axes. invert_xaxis() and a reversed set_xlim() flip the direction of the axis instead, and 'top' is not an axis scale.

**905.** C. invert_yaxis() flips the direction of the y-axis, so the first category moves to the top. This is the same ordering issue as with barh() in Lecture 3, where the first row is drawn at the bottom. The other calls change the scale, the tick side or the spacing.

**906.** A, B, E. Reading the dots: the range slides left from 14-17 hours for Newborns to 7-8 for Older adults, and the connecting line shortens from 3 hours to 1 hour, so the range narrows with age. Young adults and Adults share 7-9 hours. This is the pattern the written part of Question 2 asks you to describe.

**907.** D. The age groups are categories with a clear order from youngest to oldest, which is ordinal data: nominal data plus a notion of order. That order is why Question 2 insists the y-axis labels are ordered correctly. The groups are labels, not measured amounts, so they are not interval or ratio data.

**908.** A, B, D. The first scatter() argument is the coast-length-to-area ratio and the second is ME / MPW as a percentage; c= colours the points by rainfall and fig.colorbar() adds the labelled scale. set_xscale('log') and set_yscale('log') make both axes logarithmic. Only set_xlabel() is called, so the y-label is still missing, and size (s=) is never set.


## A2 Assignment 2

**909.** C. The assignment states that you do not have access to the underlying data distribution, which is the normal input for Seaborn box plots; college-earnings.csv gives the 10th, 25th, 50th, 75th and 90th percentiles directly. Seaborn is allowed, and it can draw horizontal boxes in custom colours when it has the raw data.

**910.** A, B, D, F. The assignment specifies boxes from the 25th to the 75th percentile with the interior line at the median, whiskers to the 10th and 90th percentiles, and empty white circles at the whisker ends. This differs from the standard box plot of the lecture, where whiskers follow 1.5 x IQR and circles are outliers.

**911.** C. The assignment says the order of the boxes is ranked according to the median values, so a school with a very high 90th percentile can still sit lower if its median line is further left. The order is clearly not alphabetical, and neither box width nor the 10th percentile is the stated ranking.

**912.** D. For a horizontal bar, left= is where the bar starts and width= is how far it extends, the counterparts of bottom= and height= for vertical bars; so the box starts at p25 and has width p75 - p25. width=p75 would overshoot to p25 + p75, and omitting left= starts the bar at zero.

**913.** C. ax.plot takes the x values then the y values, so [p10, p90] with [y, y] is a horizontal line at height y, and scatter with a white face and dark edge gives the empty white circles at its ends. Swapping the lists draws a vertical line, and histograms or a box plot of two numbers do not produce the required marks.

**914.** A, B, C, F. The assignment requires the title and sub-title to be present and left-justified with the title larger and bold, the x-axis ticks as shown with grey dotted guide lines, and gives one hex colour per school. The schools are named on the y-axis, so there is no legend, and the data contains no individual points to show as outliers.

**915.** B. Grid lines belonging to the x-axis ticks are the vertical ones, so axis='x' with linestyle=':' gives vertical dotted lines in grey. axis='y' with '--' would draw horizontal dashed lines, tick_params with length=0 hides tick marks, and moving a spine does not add guide lines.

**916.** B, C, D, E. The assignment describes a series of histograms of average monthly global temperature deviations per decade relative to the 1951-1980 average, which the dashed white line represents. Colours come from the 'coolwarm' palette according to each decade's mean deviation, every histogram is outlined in black, and all bins have the same width.

**917.** C. Position along the x-axis is the temperature deviation from the fixed 1951-1980 average, so histograms further right mean warmer months; the 2010s have a mean deviation of roughly +0.8 degrees C. The baseline is a single fixed line, and the message is the shift in location, not the height or width of the histograms.

**918.** C. melt converts the twelve month columns into key-value pairs, keeping Year as the identifier, so each row holds one year, one month name and one temperature deviation. pivot goes the other way (un-melt), groupby with mean aggregates rather than reshapes, and sorting leaves the wide layout unchanged.

**919.** B. binwidth= sets how wide each bin is, so giving every decade the same value yields equal-width bins regardless of each decade's range. stat= changes what the bar heights mean, multiple= controls how several hue groups are arranged, and cumulative= turns the histogram into a running total.

**920.** A, B, D. From Lecture 5, ax.set_facecolor sets the background inside the axes while fig.patch.set_facecolor sets it outside. The assignment hints that sns.color_palette() can create a palette for sampling colours; you then pick one colour per decade yourself, based on its mean deviation, and pass it to the plot. Setting a global palette does not make that choice for you.

**921.** A, B, C, E. The assignment allows only pandas, Matplotlib and Seaborn (with their dependencies), requires a single ZIP per group, asks that all cells run in order so figures are reproducible, and asks for an attribution section. Written responses belong in a separate cell of the notebook, and no other plotting library is permitted.

**922.** A, B, C, F. melt gives one row per year and month, integer division by 10 times 10 maps 2010-2019 to 2010, and the filter keeps that decade's monthly values, about 120 of them. binwidth=0.1 fixes the bin width and edgecolor='black' outlines the bars; ax.plot([0, 0], [0, 40]) joins (0, 0) to (0, 40), a vertical line at zero deviation, which is the 1951-1980 average.


## A3 Assignment 3

**923.** D. The assignment says a diverging bar plot is a variant that has bars extending in either direction around some baseline value, for example when categories have negative and positive values for disagreement and agreement. Bars from one edge are an ordinary stacked bar chart, bars around a circle are a polar plot, and a grid of squares is a waffle chart.

**924.** B, C, E. The assignment says the baseline value is commonly zero, but the bars could be diverging around some other value relevant to the data set, such as a mean value, and gives negative and positive values for disagreement and agreement as the example. A baseline at the left edge would give an ordinary single-direction bar chart.

**925.** A. The assignment states that the 'Don't know' category is centred across the zero baseline. It belongs to neither the important nor the not important side, so it straddles the line between them.

**926.** C, D, E, F. The bars are drawn relative to the zero baseline, marked by the vertical dotted line: not important responses go left, important responses go right and Don't know is centred on the line. Both sides are labelled with positive percentages, so the left-hand 20 % is a magnitude, not a negative share. The bars start at different places because each country's left-hand total differs.

**927.** C. In a single-direction stacked bar only the first segment starts from a common edge, so the combined 'important' share floats and is hard to compare between countries. Aligning the bars on the zero baseline gives the important side and the not important side a common starting line each. Both designs show the same categories and percentages and both still need colour for the individual responses.

**928.** B. left= gives the x position where each horizontal bar starts and the bar then extends by its width. Starting at -dk / 2 with width dk makes the segment run from -dk / 2 to +dk / 2, which is centred on zero. left=0 puts it entirely on the right, and left=-dk puts it entirely on the left.

**929.** D. ax.axvline(0, ...) draws a vertical line at x = 0, and linestyle=':' makes it dotted. axhline draws a horizontal line at y = 0, set_xlim changes the axis range without drawing anything, and grid(axis='y') draws horizontal guide lines at the y ticks.

**930.** B, C, D, E. The assignment lists the white gaps delineating each category, the horizontal guide lines (which are only on the left-hand side), the title and other annotations, the ordering of countries, and the vertical dotted line for the baseline value. There is no pie inset, and the guide lines do not span the full width.

**931.** D. 15 rows by 20 columns gives 300 squares, and the three values sum to 300, so every square is one labelled image (one data point), as the assignment specifies. 35 would be rows plus columns, and a 100-square waffle is the percentage version, which is not what this grid is.

**932.** A, C, D, E. The assignment asks for true squares, white separating lines with the same spacing in both directions, the component order shown in the image (men on bottom, ambiguous on top), and a legend above the waffles. Each square represents one data point, not ten, and nothing is said about sorting by size.

**933.** B. With one square per data point, counts can be read directly and even two images out of 300 appear as two distinct squares; in a pie they would be a sliver of less than one percent. Equal-sized grids are also easier to compare across occupations than angles. Pie charts are not limited to three slices, and the assignment's waffle figure does have a legend.

**934.** A, D, E. The figure shows the generated images for high-paying occupations as mostly perceived men, with Engineer the extreme case at all but two images, while perceived women appear far more often in low-paying occupations such as cashier, teacher, social worker and housekeeper. Ambiguous images are a small minority, and the splits clearly differ between occupations, which is the point of the chart.


## A4 Assignment 4

**935.** D. The assignment states that radial designs often pair well with periodic data, and the visualization uses the periodicity of 24 hours, so the end of the day joins up with its start. Exact values are not easier to read on a radial axis, and the assignment still requires all labels and annotations.

**936.** A, D, E. The assignment supplies births.csv with the date and time of every birth in the USA in 2022, from the National Center for Health Statistics, and limits imports to pandas, Matplotlib, Seaborn and math or NumPy. The original graphic by Nadieh Bremer and Zan Armstrong used data for 2014, and no interactivity is asked for.

**937.** B. The average per minute is the total number of births divided by the total number of minutes in the year: 1440 minutes per day times 365 days is 525,600 minutes, and 3.67 million divided by that is about 7. Dividing by 365 gives births per day, and dividing by 24 × 365 gives births per hour.

**938.** A. Each minute of the day occurs once on every day of the year, so a count for one minute of the day is a total over 365 days. The assignment says to normalize on a yearly scale by dividing by 365 days, which brings the values to around 7. Dividing by the total would give proportions, not babies per minute.

**939.** B, C, E. The region between the average line and the actual line is coloured with a blue gradient below the average and a red gradient above it, using a discrete number of colours. It takes three steps, not one, to cover a 25% increase or decrease from the average. Month is not shown at all.

**940.** C. Three bands cover 25%, so 50% needs 2 × 3 = 6 bands. Each band therefore covers 25% / 3, about 8.3% of the average. Twelve bands, the full list of above-average colours supplied, would correspond to 100% above the average.

**941.** D. A 25% change from the average is avg * 0.25 babies per minute, and that change is split into three equal bands, so one band is avg * 0.25 / 3. With an average of about 7, that is roughly 0.58 babies per minute. The expression 0.25 / 3 leaves out the average, so it is a fraction and not a height.

**942.** A. fill_between() colours between two lines, here the constant average and the births curve, and where= limits the fill to the positions where the condition is true. The assignment hints at fill_between() for colouring the region between the actual data and the average line. '#FBA41B' is the first colour in the assignment's list for values higher than the average.

**943.** B. FF is 255 for red, DE is 13 × 16 + 14 = 222 for green, and 00 is 0 for blue. Red plus green with no blue gives yellow in the additive model, which matches the assignment's description of the yellow average line.

**944.** A, B, E. The list of required elements includes the coloured region between the data and the average line, the average line in #FFDE00, dashed lines for 6 and 9 babies per minute, the angular axis at a radius of 11 babies per minute with circle tick marks for each hour, and all labels and annotations. No monthly chart or rainbow colour map is involved.

**945.** A, B, C. Bands inside the yellow average line mean the actual number is below average, which happens at night, and bands outside it mean above average, with the large spike just after 8 AM. The radius encodes babies per minute, and the angle encodes the time of day over the 24-hour cycle.

**946.** B. 6:00 AM is minute 360, and 360 / 1440 is a quarter of the day, so theta is 2π × 0.25 = π/2. Noon (minute 720) gives π, half a turn, which is why Noon sits opposite Midnight in the assignment's figure.


## A5 Assignment 5

**947.** B. The instructions allow pandas, Matplotlib, Seaborn and ipywidgets only, with interactivity added through ipywidgets. Plotly Express would make the interactivity easy, but it is not on the permitted list.

**948.** A, B, C. The dropdown filters the data by the origin of the diamonds: Natural, Lab, or All for no filtering, and the heat map updates to match. The colour map stays 'mako' and the cells always show average carat.

**949.** D. Cells show average carat, and the highest averages sit at J/I colour with SI2 clarity, the poorest grades; the assignment states this reading directly. The heat map shows neither counts nor prices, so claims about how many diamonds were sold or what they cost cannot be read from it.

**950.** A. sns.heatmap() takes the colour map through cmap= and the colour scale limits through vmin= and vmax=. palette=, range=, xlim= and ylim= are not heatmap arguments, and center= sets the midpoint of a diverging colour map, not a limit.

**951.** C. Without fixed limits the colour scale would rescale to each filtered subset, and the same colour would mean different average carats for Natural, Lab and All. Fixed limits let the viewer compare the three views. The limits have no effect on speed or on the order of the axes.

**952.** C. Selecting the columns with an explicit list puts them in the required order from SI2 to IF, the same technique the Plotly Express lecture uses before px.imshow(). Sorting the labels alphabetically in either direction cannot give this order, and sort_values() reorders the rows.

**953.** A, B, D, F. The assignment lists toggle buttons for boy and girl names, a text box accepting several space-separated names, case-insensitive input and a maximum of six highlighted names. A year slider and hover tooltips are not among the required features.

**954.** A. Only the top 100 baby names in 2020 are included, and the rank of each over 1996 to 2020 is drawn as a faded grey line. The typed names are the ones drawn in colour on top of this grey background.

**955.** A, B, D. A matching name has its line coloured (six hex colours are specified), gets a point at each year, and appears in the legend capitalized. The grey lines of the other top-100 names stay in the background, so the name is highlighted and nothing is filtered out.

**956.** A, C, D, F. The chart needs an inverted y-axis, no axis labels, x ticks every 2 years and horizontal grid lines at the y ticks. The grid lines are horizontal, not vertical, and the left, right and top borders are removed.

**957.** D. The toggle includes one subset of the data and excludes the other, which is filtering (a toggle selection of categorical items). The text box adds visual emphasis to chosen names while the rest stay visible, which is highlighting through an input box; the lecture shows the original chart as a highlighting example.

**958.** B. The assignment describes a dropdown menu for origin, toggle buttons for boy and girl names and a text box for names, which correspond to the Dropdown, ToggleButtons and Text widgets. Listing the same three classes with Text first puts them in the wrong order, and sliders or integer boxes do not suit categories or names.

**959.** B. lower() makes the input case insensitive, split() separates the names at spaces into a list, and [:6] keeps at most six of them. The slice is applied to the list of names, not to the characters of the string.

**960.** D. capitalize() returns 'Otis': first character upper case and the rest lower case. upper() gives 'OTIS', lower() gives 'otis', and strip() only removes surrounding whitespace.

**961.** B. The borders of a Matplotlib plot are its spines, and hiding the left, right and top spines leaves only the bottom one. tick_params() only removes tick marks, grid() controls grid lines, and ax.axis('off') hides every border together with the ticks and tick labels.

**962.** A. The ticks are 1 followed by 100, 200, ..., 1000, so 1 has to be added to the multiples of 100. range(0, 1000, 100) gives 0 to 900, range(1, 1001, 100) gives 1, 101, 201, ..., and range(100, 1000, 100) misses both 1 and 1000.

**963.** D. pivot_table() with index='colour', columns='clarity', values='carat' and aggfunc='mean' produces the colour-by-clarity grid of average carat that sns.heatmap() needs. Counts would need aggfunc='count', and the rows are colours because colour is the index.

**964.** B. widgets.interact() displays the widget and calls the function with the widget's current value as the origin argument, again each time the value changes, which is how the heat map updates with the dropdown. It does not loop over the options or save files.

**965.** A. ax.grid(axis='y') draws a grid line at each y-axis tick, and those lines run horizontally. axis='x' gives vertical lines at the x ticks, axhline() draws one single line, and set_yticks([]) removes the ticks.

**966.** C. range() stops before its end value, so the end must be 2021 for 2020 to be included, and the step of 2 gives every second year. Ending at 2020 stops at 2018, leaving out the step gives every year, and range(2, 2021, 1996) mixes up the start and step, giving only 2 and 1998.

**967.** A. ax.invert_yaxis() reverses the direction of the y-axis so that small values (rank 1) are at the top. set_ylim(1, 1000) keeps 1 at the bottom, set_yticks() only changes which ticks are shown, and invert_xaxis() would reverse the years.

**968.** A, B, D. The assignment fixes the colour bar to 0.5 and 1.4, asks for the 'mako' colour map, and orders colour and clarity so that colourless (D), internally flawless (IF) diamonds are in the top right. The dropdown chooses the origin (All, Natural, Lab), and no cell annotations are asked for.

**969.** A, B, C. ToggleButtons lets the user select exactly one of its options and exposes it as .value; a Text widget's .value is the typed string, and description= is the label shown beside it. Splitting the string into names is left to the plotting code, for example with text.lower().split().


## A6 Assignment 6

**970.** A. Plotting draws the raw coordinates of each layer on the same Axes. Canada's coordinates are in metres in EPSG:3347 while the universities are in degrees, so the two layers do not line up; the assignment says you need to reconcile the differences between the coordinate reference systems.

**971.** C. to_crs changes the coordinate reference system of a GeoDataFrame and recomputes the geometry column, so the points are expressed in the same metre-based system as the Canada map. merge joins tables, fillna fills missing values, and plot's first argument is a column to colour by.

**972.** C. A choropleth colours defined regions that together form the landscape, each by a quantitative variable. Universities are individual locations, so a proportional symbol map, a dot at each location with its size scaled to the value, suits them.

**973.** B. In the lecture's proportional symbol map the dots are drawn with markersize set to the quantitative column divided by a constant, so the dot size scales with the value. cmap chooses a colour map, edgecolor the outline colour, and figsize the size of the whole figure.

**974.** D. The assignment describes the inset as a close-up view of Southern Ontario, where there is a high density of universities. On the national map their symbols pile on top of each other; the inset gives the detail while the overview provides context.

**975.** A, C, D. Question 1 asks for a GeoPandas proportional symbol map with point size scaled to the total number of students, a pale yellow Canada (#FFFFE5) with highlighted provincial and territorial borders, red universities (#A50F15), and titles for the map and the inset. All universities share one colour, and Folium is used only in Question 3.

**976.** C. Three minutes is 180 seconds, and with one row every 10 seconds that is every 18th row. A step of 3 would give 30-second intervals, a step of 10 gives 100-second intervals, and a step of 180 gives 30-minute intervals.

**977.** C. The assignment states that the shadows not being perfect circles is a reflection of the curvature of the Earth: the shadow falls on a curved surface, which is then drawn on a flat map.

**978.** D. Both layers must share one CRS, and the instruction fixes it as the umbra data's, so it is the Canada map that is reprojected with to_crs, using the CRS reported by umbra.crs. Converting the umbra data to EPSG:3347 would be the opposite of what is asked.

**979.** A. alpha sets the opacity of the drawn shapes, so a value between 0 and 1 gives partial transparency, and overlapping shadows appear darker. zorder controls drawing order, cmap maps a data column to colours, and rasterized affects how elements are stored when saving.

**980.** A, B, D. Question 3 recreates the eclipse path in Folium with the ESRI WorldTopoMap tile set, shadows filled with a partially transparent grey, the same shadow timing as Question 2 (3-minute intervals), and the map initially centred on the Atlantic provinces.

**981.** C. folium.Map takes location (the centre as latitude and longitude) and zoom_start (the starting zoom level). xlim and ylim belong to Matplotlib Axes, and key_on and columns are arguments of folium.Choropleth.

**982.** A, C, D. GeoPandas plots are built on Matplotlib and let you pick the CRS with to_crs, whereas Folium is built on the JavaScript library Leaflet, works like Google Maps with tile sets, and only uses EPSG:4326. Both questions ask for partially transparent shadows.

**983.** B. GeoPandas reads both shapefiles and GeoJSON with read_file. A shapefile is a collection of files: .shp holds the shapes, .shx an index into it and .dbf the associated data, with only .prj (projection and CRS) described as optional.

**984.** A, C, D. The universities file is in EPSG:4326 (latitude and longitude) and holds student numbers, research funding and location; the Statistics Canada map is in EPSG:3347 with units in metres; the NASA umbra file has one shadow location every 10 seconds. The provincial boundaries come from canada.shp.

**985.** A, C, D. Question 2 asks for a GeoPandas and Matplotlib map with land in '#9B9E7F', partially transparent black shadows at 3-minute intervals, a timestamp on each shadow and a title, using the coordinate reference system associated with the umbra data set. The tile set belongs to the Folium map of Question 3.
