import React, { useState } from "react";
import { BrowserRouter, Routes, Route, useNavigate } from "react-router-dom";
import "./App.css";
import Treatment from "./Treatment";

function Home() {
    const [image, setImage] = useState(null);
    const [result, setResult] = useState(null);
    const [loading, setLoading] = useState(false);
    const navigate = useNavigate();

    const handleSubmit = async(e) => {
        e.preventDefault();
        if (!image) return;

        setLoading(true);
        setResult(null);

        const formData = new FormData();
        formData.append("image", image);

        try {
            const res = await fetch("http://127.0.0.1:5000/predict", {
                method: "POST",
                body: formData,
            });

            const data = await res.json();
            if (!data.error) setResult(data);
        } catch {
            alert("Backend error");
        }

        setLoading(false);
    };

    return ( <
        div className = "app" >
        <
        div className = "overlay" > < /div>

        <
        div className = "card" >
        <
        h1 > 🌱Crop Stress Detection < /h1>

        <
        form onSubmit = { handleSubmit } >
        <
        input type = "file"
        onChange = {
            (e) => setImage(e.target.files[0])
        }
        /> <
        button type = "submit" > Analyze Leaf < /button> < /
        form >

        {
            loading && < p > Analyzing... < /p>}

            {
                result && ( <
                    div className = "result" >
                    <
                    h2 > 🌱Plant: { result.plant } < /h2> <
                    h3 > 🦠Status: { result.status } < /h3> <
                    p > Confidence: { result.confidence } % < /p>

                    <
                    div className = "confidence-bar" >
                    <
                    div className = "confidence-fill"
                    style = {
                        { width: `${result.confidence}%` }
                    } >
                    <
                    /div> < /
                    div >

                    {!result.isHealthy && ( <
                            button className = "treatment-btn"
                            onClick = {
                                () =>
                                navigate("/treatment", {
                                    state: { treatment: result.treatment },
                                })
                            } >
                            View Treatment <
                            /button>
                        )
                    } <
                    /div>
                )
            } <
            /div> < /
            div >
        );
    }

    function App() {
        return ( <
            BrowserRouter >
            <
            Routes >
            <
            Route path = "/"
            element = { < Home / > }
            /> <
            Route path = "/treatment"
            element = { < Treatment / > }
            /> < /
            Routes > <
            /BrowserRouter>
        );
    }

    export default App;