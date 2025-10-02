const { confirm } = require("./appControls/confirmWindow.jsx");

const isUnsavedConfirm = () => {
    confirm("Confirm", {
        message: 'Unsaved data',
        style: { zIndex: "5000" },
        description: "You have unsaved data, are you sure you want to leave this page?",
        abortLabel: "Cancel",
        abortCommand: "Cancel",
        confirmLabel: "Yes",
        confirmCommand: "Yes",
    }).then((response) => {
        if (response === "Yes") {
            return true;
        }
    });
}

module.exports = {
    isUnsavedConfirm,
};