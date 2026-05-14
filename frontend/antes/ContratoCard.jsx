// ============================================================
// ❌ COMPONENTE COM PROBLEMAS — frontend/antes/ContratoCard.jsx
// LAB 4: Ative a skill react-component-standards para refatorar
// Prompt: "Refatore este componente seguindo os padrões do projeto"
// ============================================================
// Problemas neste arquivo:
//  - Sem TypeScript (arquivo .jsx)
//  - Props sem tipagem
//  - CSS inline em vez de Tailwind
//  - Sem acessibilidade (sem aria, sem elementos semânticos)
//  - <div> clicável em vez de <button>
//  - Lógica de negócio dentro do componente
//  - Cores hardcoded para status
//  - Sem tratamento de loading/error/empty
//  - Nome de variável em inglês
//  - Sem PropTypes ou TypeScript
// ============================================================

import React, { useState, useEffect } from 'react'

// ❌ sem tipos nas props
function ContratoCard(props) {
  const [show, setShow] = useState(false)

  // ❌ lógica de negócio no componente
  const getColor = (status) => {
    if (status == 'aprovado') return 'green'      // ❌ == ao invés de ===
    if (status == 'pendente') return 'yellow'
    if (status == 'cancelado') return 'red'
    return 'gray'
  }

  // ❌ useEffect sem dependency array
  useEffect(() => {
    console.log('rendered')  // ❌ console.log em produção
  })

  // ❌ cálculo de vigência no render — deveria ser util/hook
  const calcVigilancia = () => {
    const inicio = new Date(props.contrato.dataInicio)
    const fim = new Date(props.contrato.dataFim)
    const diff = fim - inicio
    return Math.floor(diff / (1000 * 60 * 60 * 24))
  }

  const formatMoney = (val) => {
    return 'R$ ' + val.toFixed(2).replace('.', ',')  // ❌ sem locale, sem Intl
  }

  return (
    // ❌ div como container — sem semântica
    <div style={{ border: '1px solid #ccc', padding: '16px', margin: '8px', borderRadius: '8px' }}>

      {/* ❌ sem semântica de heading */}
      <div style={{ fontSize: '18px', fontWeight: 'bold', marginBottom: '8px' }}>
        Contrato #{props.contrato.id}
      </div>

      {/* ❌ badge sem acessibilidade */}
      <div style={{
        display: 'inline-block',
        background: getColor(props.contrato.status),  // ❌ cor hardcoded string
        color: 'white',
        padding: '2px 8px',
        borderRadius: '4px',
        fontSize: '12px'
      }}>
        {props.contrato.status}
      </div>

      <div style={{ marginTop: '8px' }}>
        <span>Valor: </span>
        <span style={{ color: 'green', fontWeight: 'bold' }}>{formatMoney(props.contrato.valor)}</span>
      </div>

      <div>Vigência: {calcVigilancia()} dias</div>

      {/* ❌ div clicável — não acessível por teclado */}
      <div
        style={{ cursor: 'pointer', color: 'blue', marginTop: '8px' }}
        onClick={() => setShow(!show)}
      >
        {show ? 'Esconder detalhes' : 'Ver detalhes'}
      </div>

      {show && (
        <div style={{ marginTop: '8px', background: '#f5f5f5', padding: '8px' }}>
          <div>Cliente: {props.contrato.clienteNome}</div>
          <div>Email: {props.contrato.clienteEmail}</div>  {/* ❌ exibe PII */}
          <div>CPF: {props.contrato.clienteCpf}</div>      {/* ❌ exibe PII */}
        </div>
      )}

      {/* ❌ botão sem aria-label, usa onClick direto sem confirmar */}
      <button
        style={{ marginTop: '8px', background: 'red', color: 'white', border: 'none', padding: '8px' }}
        onClick={() => props.onCancel(props.contrato.id)}  // ❌ prop sem tipo definido
      >
        Cancelar
      </button>
    </div>
  )
}

export default ContratoCard
