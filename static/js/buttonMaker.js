const btnMaker = (label, msg,id) => {
    const $btnDiv = $('#btns')
    let $btnElement 
    if ($btnDiv) {
        $btnElement = $("<button>", {
            id: `btn${id}`,
            class: 'w-full sm:w-auto bg-blue-300 hover:bg-blue-700 font-bold py-3 px-8 rounded-full transition duration-200 shadow-lg cursor-pointer',
            text: label,
        })
        $btnElement.click(() => {
            sendMessage(msg)
        })
        $btnDiv.append($btnElement)
    }  
}
