import {Fragment,useCallback,useContext,useEffect} from "react"
import {Button as RadixThemesButton,Flex as RadixThemesFlex,Heading as RadixThemesHeading,Separator as RadixThemesSeparator,Text as RadixThemesText,TextField as RadixThemesTextField} from "@radix-ui/themes"
import DebounceInput from "react-debounce-input"
import {EventLoopContext,StateContexts} from "$/utils/context"
import {ReflexEvent,isNotNullOrUndefined} from "$/utils/state"
import {jsx} from "@emotion/react"




function Debounceinput_eb1eb056091de0db2170f9966ab2bade () {
  const reflex___state____state__ai_document_search_sakshi___ai_document_search_sakshi____app_state = useContext(StateContexts.reflex___state____state__ai_document_search_sakshi___ai_document_search_sakshi____app_state)
const [addEvents, connectErrors] = useContext(EventLoopContext);

const on_change_bb20e9a0d69d8ceca240c4a44be08486 = useCallback(((_e) => (addEvents([(ReflexEvent("reflex___state____state.ai_document_search_sakshi___ai_document_search_sakshi____app_state.set_question", ({ ["value"] : _e?.["target"]?.["value"] }), ({  })))], [_e], ({  })))), [addEvents, ReflexEvent])

  return (
    jsx(DebounceInput,{css:({ ["width"] : "100%" }),debounceTimeout:300,element:RadixThemesTextField.Root,onChange:on_change_bb20e9a0d69d8ceca240c4a44be08486,placeholder:"Ask something...",value:(isNotNullOrUndefined(reflex___state____state__ai_document_search_sakshi___ai_document_search_sakshi____app_state.question_rx_state_) ? reflex___state____state__ai_document_search_sakshi___ai_document_search_sakshi____app_state.question_rx_state_ : "")},)
  )
}


function Button_c14a3e4a63b951b816621683aef7bc19 () {
  const [addEvents, connectErrors] = useContext(EventLoopContext);

const on_click_0ad30e555cbb26a78bd6bb0a779de166 = useCallback(((_e) => (addEvents([(ReflexEvent("reflex___state____state.ai_document_search_sakshi___ai_document_search_sakshi____app_state.ask_ai", ({  }), ({  })))], [_e], ({  })))), [addEvents, ReflexEvent])

  return (
    jsx(RadixThemesButton,{color:"blue",css:({ ["width"] : "100%" }),onClick:on_click_0ad30e555cbb26a78bd6bb0a779de166},"Ask AI")
  )
}


function Text_80dce76c1df77810b59411305fa7c063 () {
  const reflex___state____state__ai_document_search_sakshi___ai_document_search_sakshi____app_state = useContext(StateContexts.reflex___state____state__ai_document_search_sakshi___ai_document_search_sakshi____app_state)



  return (
    jsx(RadixThemesText,{as:"p",css:({ ["fontSize"] : "18px" })},reflex___state____state__ai_document_search_sakshi___ai_document_search_sakshi____app_state.answer_rx_state_)
  )
}


export default function Component() {





  return (
    jsx(Fragment,{},jsx(RadixThemesFlex,{css:({ ["display"] : "flex", ["alignItems"] : "center", ["justifyContent"] : "center", ["height"] : "100vh" })},jsx(RadixThemesFlex,{align:"start",className:"rx-Stack",css:({ ["width"] : "50%" }),direction:"column",gap:"4"},jsx(RadixThemesHeading,{size:"8"},"\ud83d\udcc4 AI Document Search"),jsx(Debounceinput_eb1eb056091de0db2170f9966ab2bade,{},),jsx(Button_c14a3e4a63b951b816621683aef7bc19,{},),jsx(RadixThemesSeparator,{size:"4"},),jsx(Text_80dce76c1df77810b59411305fa7c063,{},))),jsx("title",{},"AiDocumentSearchSakshi | Index"),jsx("meta",{content:"favicon.ico",property:"og:image"},))
  )
}