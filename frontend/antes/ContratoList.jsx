// ============================================================
// ❌ COMPONENTE COM PROBLEMAS — frontend/antes/ContratoList.jsx
// LAB 4: Refatore usando a skill react-component-standards
// ============================================================
// Problemas:
//  - Sem TypeScript
//  - Fetch direto no componente (sem hook customizado)
//  - Sem tratamento de loading / error / empty
//  - Sem acessibilidade na lista
//  - URL hardcoded
//  - any implícito nas props
// ============================================================

import React, { useState, useEffect } from 'react'
import ContratoCard from './ContratoCard'

function ContratoList() {
  const [data, setData] = useState(null)  // ❌ null em vez de []
  const [loading, setLoading] = useState(false)

  // ❌ fetch direto no componente — deveria ser hook/service
  useEffect(() => {
    setLoading(true)
    fetch('http://localhost:5000/contratos')  // ❌ URL hardcoded
      .then(r => r.json())
      .then(d => {
        setData(d)
        setLoading(false)
      })
      // ❌ sem catch — erros silenciados
  }, [])

  if (loading) return <div>Carregando...</div>  // ❌ sem skeleton

  // ❌ sem estado vazio
  // ❌ sem tratamento de erro

  return (
    // ❌ div em vez de ul/section semântico
    <div>
      <div style={{ fontSize: '24px', marginBottom: '16px' }}>Meus Contratos</div>
      {data && data.map(c => (
        // ❌ key usando index implícito via map sem key
        <ContratoCard contrato={c} onCancel={(id) => console.log('cancelar', id)} />
      ))}
    </div>
  )
}

export default ContratoList
