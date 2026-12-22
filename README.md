# Cirrhosis documentation at discharge

Interactive numerical reproduction of two frozen scoring models for the Hengzhou study. The calculator runs entirely in a browser component served by Streamlit. It contains fitted parameters and fictional examples only.

**Research demonstration only. Never enter real patient data or use the outputs to guide care.**

## Running the application

Use Python 3.12 with the pinned dependencies. The Streamlit Community Cloud entry point is `app.py`.

    python -m pip install -r requirements.txt
    streamlit run app.py

## Interpretation

The outcome was a mention of cirrhosis in the discharge diagnosis of a single admission. Adults came from selected steatosis and cirrhosis discharge lists. Development used 5,441 patients and same-hospital temporal evaluation used 2,162 other patients. Disease status was not independently adjudicated. The study cannot establish previously undiagnosed disease or progression.

Age, recorded sex, platelet count, AST and ALT are required. The other nine laboratory fields can be blank. Both models use logged positive laboratory measurements, development medians for missing optional measurements, fixed standardization and a fitted logistic calibration. The neural network has 32 rectified linear units. The comparator uses logistic regression with all 14 inputs. FIB-4 is a separate index on its original scale.

The displayed laboratory units are assumptions that require source verification. Each estimate refers to discharge documentation within the selected study population. One example cannot reproduce the fixed number of reviews in a ranked cohort. No clinical threshold, diagnosis or treatment recommendation is provided.

## Privacy

Calculations run locally in JavaScript. The component does not upload, persist or transmit entered values. The hosting service may process connection metadata. The public files contain no patient records or identifiers.
