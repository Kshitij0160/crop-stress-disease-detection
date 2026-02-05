import React from "react";
import { useLocation, useNavigate } from "react-router-dom";
import "./App.css";

function Treatment() {
    const location = useLocation();
    const navigate = useNavigate();

    const treatment = location.state && location.state.treatment;

    if (!treatment) {
        return ( <
            div className = "app" >
            <
            div className = "overlay" > < /div> <
            div className = "card" >
            <
            h2 > No treatment data available < /h2> <
            button onClick = {
                () => navigate("/")
            } > Go Back < /button> < /
            div > <
            /div>
        );
    }

    return ( <
        div className = "app" >
        <
        div className = "overlay" > < /div>

        <
        div className = "card" >
        <
        h1 > 🧪Treatment Advisory < /h1>

        <
        h2 > 🌱Plant: { treatment.plant } < /h2> <
        h3 > 🦠Disease: { treatment.disease } < /h3>

        <
        h3 > 💊Pesticide < /h3> <
        p > < strong > { treatment.pesticide.name } < /strong></p >
        <
        p > { treatment.pesticide.application } < /p>

        <
        h3 > 🌱Fertilizer < /h3> <
        p > { treatment.fertilizer.recommendation } < /p> <
        p > < em > { treatment.fertilizer.reason } < /em></p >

        <
        h3 > ⚠Precautions < /h3> <
        ul > {
            treatment.precautions.map((p, i) => ( <
                li key = { i } > { p } < /li>
            ))
        } <
        /ul>

        <
        button onClick = {
            () => navigate("/")
        } > ⬅Back < /button> < /
        div > <
        /div>
    );
}

export default Treatment;