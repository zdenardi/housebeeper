const sendMessage = (msgContent) => {
        fetch("/send", {
          headers: {
            "Content-Type": "application/json",
          },
          method: "POST",
          body: JSON.stringify({ msg: msgContent }),
        })
          .then(() => console.log("Help signal sent successfully."))
          .catch((error) =>
            console.error("Failed to send help signal:", error),
          );
};
