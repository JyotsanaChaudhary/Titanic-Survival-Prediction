const survived = Number(window.chartData.survived);
const notSurvived = Number(window.chartData.notSurvived);

new Chart(document.getElementById("pieChart"), {
    type: "pie",
    data: {
        labels: ["Survived", "Not Survived"],
        datasets: [{
            data: [survived, notSurvived],
            backgroundColor: [
                "#22C55E",
                "#EF4444"
            ]
        }]
    }
});

new Chart(document.getElementById("barChart"), {
    type: "bar",
    data: {
        labels: [
            "1st Class",
            "2nd Class",
            "3rd Class"
        ],
        datasets: [{
            label: "Survival %",
            data: window.chartData.classSurvival,
            backgroundColor: [
                "#3B82F6",
                "#06B6D4",
                "#6366F1"
            ]
        }]
    }
});